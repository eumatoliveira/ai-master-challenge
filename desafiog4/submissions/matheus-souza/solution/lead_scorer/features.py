"""Feature engineering for open-deal prioritization. / Engenharia de features para priorizacao de deals abertos."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .constants import CLOSED_STAGES, OPEN_STAGES, STAGE_MOMENTUM
from .data import DatasetBundle


@dataclass(slots=True)
class FeatureContext:
    reference_date: pd.Timestamp
    global_win_rate: float
    median_won_cycle_days: int
    historical_deals: int
    warnings: list[str]


def _safe_rank(series: pd.Series, ascending: bool = True) -> pd.Series:
    if series.dropna().empty:
        return pd.Series(0.5, index=series.index, dtype="float64")
    ranked = series.rank(pct=True, ascending=ascending, method="average")
    return ranked.fillna(ranked.median() if not ranked.dropna().empty else 0.5)


def _smoothed_rates(closed_df: pd.DataFrame, group_column: str, global_win_rate: float, strength: int = 8) -> pd.Series:
    grouped = closed_df.groupby(group_column)["is_won"].agg(["sum", "count"])
    smoothed = (grouped["sum"] + (global_win_rate * strength)) / (grouped["count"] + strength)
    return smoothed


def _build_modeling_frame(bundle: DatasetBundle) -> pd.DataFrame:
    pipeline = bundle.sales_pipeline.copy()
    frame = pipeline.merge(bundle.accounts, on="account", how="left")
    frame = frame.merge(bundle.products, on="product", how="left")
    frame = frame.merge(bundle.sales_teams, on="sales_agent", how="left")
    return frame


def build_open_deals_dataset(bundle: DatasetBundle) -> tuple[pd.DataFrame, FeatureContext]:
    """Return engineered features for open deals and metadata for explanations."""

    modeling_frame = _build_modeling_frame(bundle)
    warnings = list(bundle.warnings)

    date_candidates = pd.concat(
        [modeling_frame["engage_date"], modeling_frame["close_date"]],
        ignore_index=True,
    ).dropna()
    reference_date = date_candidates.max() if not date_candidates.empty else pd.Timestamp.utcnow().normalize()

    closed_df = modeling_frame.loc[modeling_frame["deal_stage"].isin(CLOSED_STAGES)].copy()
    closed_df = closed_df.assign(is_won=(closed_df["deal_stage"] == "Won").astype(int))
    historical_deals = int(len(closed_df))
    global_win_rate = float(closed_df["is_won"].mean()) if historical_deals else 0.5

    won_df = closed_df.loc[closed_df["deal_stage"] == "Won"].copy()
    won_df = won_df.assign(won_cycle_days=(won_df["close_date"] - won_df["engage_date"]).dt.days)
    valid_cycle_days = won_df["won_cycle_days"].dropna()
    median_won_cycle_days = int(valid_cycle_days.median()) if not valid_cycle_days.empty else 45

    if historical_deals < 100:
        warnings.append("Historical closed-deal sample is small; win priors fall back heavily to the global rate.")

    group_rates = {
        "sales_agent": _smoothed_rates(closed_df, "sales_agent", global_win_rate),
        "manager": _smoothed_rates(closed_df, "manager", global_win_rate),
        "regional_office": _smoothed_rates(closed_df, "regional_office", global_win_rate),
        "product": _smoothed_rates(closed_df, "product", global_win_rate),
        "series": _smoothed_rates(closed_df, "series", global_win_rate),
        "sector": _smoothed_rates(closed_df, "sector", global_win_rate),
    }

    open_df = modeling_frame.loc[modeling_frame["deal_stage"].isin(OPEN_STAGES)].copy()
    if open_df.empty:
        context = FeatureContext(
            reference_date=reference_date,
            global_win_rate=global_win_rate,
            median_won_cycle_days=median_won_cycle_days,
            historical_deals=historical_deals,
            warnings=warnings,
        )
        return open_df, context

    for column, rate_series in group_rates.items():
        open_df.loc[:, f"{column}_win_rate"] = open_df[column].map(rate_series).fillna(global_win_rate)

    # EN: Blend people, region, product and sector so one thin slice does not dominate the score alone.
    # PT: Mistura pessoa, regiao, produto e setor para uma fatia pequena nao dominar o score sozinha.
    open_df.loc[:, "historical_win_signal"] = (
        (open_df["sales_agent_win_rate"] * 0.23)
        + (open_df["manager_win_rate"] * 0.17)
        + (open_df["regional_office_win_rate"] * 0.12)
        + (open_df["product_win_rate"] * 0.20)
        + (open_df["series_win_rate"] * 0.10)
        + (open_df["sector_win_rate"] * 0.18)
    )

    open_df.loc[:, "stage_momentum"] = open_df["deal_stage"].map(STAGE_MOMENTUM).fillna(0.5)

    current_year = int(reference_date.year)
    company_age = (current_year - open_df["year_established"]).clip(lower=0, upper=100)
    age_rank = _safe_rank(company_age)
    revenue_rank = _safe_rank(open_df["revenue"])
    employee_rank = _safe_rank(open_df["employees"])
    open_df.loc[:, "account_fit"] = (revenue_rank * 0.45) + (employee_rank * 0.35) + (age_rank * 0.20)

    open_df.loc[:, "engage_date_missing"] = open_df["engage_date"].isna()
    open_df.loc[:, "age_days"] = (reference_date - open_df["engage_date"]).dt.days
    age_ratio = (open_df["age_days"] / max(median_won_cycle_days, 1)).clip(lower=0)
    freshness_score = 0.92 - (age_ratio * 0.35)
    freshness_score = freshness_score.clip(lower=0.18, upper=0.96)
    open_df.loc[:, "freshness_score"] = freshness_score
    # EN: Prospecting often lacks engage_date in this dataset, so we use a neutral fallback.
    # PT: Prospecting muitas vezes nao tem engage_date neste dataset, entao usamos fallback neutro.
    open_df.loc[open_df["engage_date_missing"], "freshness_score"] = 0.58

    open_deal_counts = open_df.groupby("sales_agent")["opportunity_id"].transform("count")
    capacity_rank = _safe_rank(open_deal_counts, ascending=True)
    open_df.loc[:, "rep_open_deals"] = open_deal_counts
    open_df.loc[:, "focus_capacity"] = capacity_rank

    account_fit_multiplier = 0.85 + (open_df["account_fit"] * 0.45)
    open_df.loc[:, "estimated_revenue_impact"] = (open_df["sales_price"].fillna(0) * account_fit_multiplier).round(0)

    context = FeatureContext(
        reference_date=reference_date,
        global_win_rate=global_win_rate,
        median_won_cycle_days=median_won_cycle_days,
        historical_deals=historical_deals,
        warnings=warnings,
    )
    return open_df, context
