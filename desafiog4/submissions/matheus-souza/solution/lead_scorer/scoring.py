"""Scoring and explanation helpers. / Helpers de score e explicacao."""

from __future__ import annotations

import pandas as pd

from .constants import COMPONENT_LABELS, COMPONENT_WEIGHTS, PRIORITY_BANDS
from .features import FeatureContext


def _band_for_score(score: float) -> str:
    for threshold, label in PRIORITY_BANDS:
        if score >= threshold:
            return label
    return PRIORITY_BANDS[-1][1]


def _why_now(row: pd.Series) -> str:
    positives = []
    if row["stage_momentum"] >= 0.8:
        positives.append("already in Engaging")
    if row["historical_win_signal"] >= 0.6:
        positives.append("strong historical win profile")
    if row["account_fit"] >= 0.7:
        positives.append("good account fit")
    if row["freshness_score"] <= 0.4:
        positives.append("aging deal needs attention")
    if row["focus_capacity"] >= 0.7:
        positives.append("rep has room to focus")

    if not positives:
        return "Balanced opportunity with enough signal to stay visible in the weekly queue."
    return "Priority now because it is " + " and ".join(positives[:2]) + "."


def _next_action(row: pd.Series) -> str:
    if row["deal_stage"] == "Engaging" and row["freshness_score"] <= 0.45:
        return "Schedule a follow-up this week and close the next qualification gap."
    if row["deal_stage"] == "Engaging":
        return "Advance the active conversation with a concrete next meeting or commercial step."
    if bool(row.get("engage_date_missing")):
        return "Move this prospect into a first live interaction to validate urgency."
    return "Confirm stakeholder interest and create a dated next step before the deal goes stale."


def _component_breakdown(row: pd.Series) -> dict[str, int]:
    return {
        label: int(round(float(row[column]) * 100))
        for column, label in COMPONENT_LABELS.items()
    }


def score_deals(open_df: pd.DataFrame, context: FeatureContext) -> pd.DataFrame:
    """Score open deals and attach plain-language explanations."""

    if open_df.empty:
        return open_df.copy()

    scored = open_df.copy()
    # EN: The score is intentionally additive and inspectable; trust matters more than complexity in V1.
    # PT: O score e propositalmente aditivo e inspecionavel; confianca importa mais que complexidade na V1.
    weighted_score = sum(scored[column] * weight for column, weight in COMPONENT_WEIGHTS.items())
    scored.loc[:, "priority_score"] = (weighted_score * 100).round(1)
    scored.loc[:, "priority_band"] = scored["priority_score"].map(_band_for_score)
    scored.loc[:, "why_now"] = scored.apply(_why_now, axis=1)
    scored.loc[:, "next_action"] = scored.apply(_next_action, axis=1)
    scored.loc[:, "score_breakdown"] = scored.apply(_component_breakdown, axis=1)

    scored = scored.sort_values(
        by=["priority_score", "estimated_revenue_impact", "deal_stage", "account", "opportunity_id"],
        ascending=[False, False, False, True, True],
        kind="mergesort",
    ).reset_index(drop=True)
    # EN: Stable sorting avoids random tie flips between reruns.
    # PT: A ordenacao estavel evita que empates mudem de ordem entre reruns.
    scored.loc[:, "queue_rank"] = scored.index + 1
    scored.loc[:, "reference_date"] = context.reference_date
    return scored
