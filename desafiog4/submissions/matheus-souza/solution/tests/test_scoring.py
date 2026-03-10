from __future__ import annotations

import pandas as pd

from lead_scorer.features import build_open_deals_dataset
from lead_scorer.scoring import score_deals


def test_only_open_deals_are_prioritized(sample_bundle) -> None:
    open_deals, context = build_open_deals_dataset(sample_bundle)
    scored = score_deals(open_deals, context)
    assert set(scored["deal_stage"].unique()) == {"Prospecting", "Engaging"}
    assert set(scored["opportunity_id"]) == {"O1", "O2"}


def test_better_deal_ranks_above_worse_deal(sample_bundle) -> None:
    open_deals, context = build_open_deals_dataset(sample_bundle)
    scored = score_deals(open_deals, context)
    assert scored.iloc[0]["opportunity_id"] == "O1"
    assert scored.iloc[0]["priority_score"] > scored.iloc[1]["priority_score"]


def test_score_is_bounded_and_explanation_fields_exist(sample_bundle) -> None:
    open_deals, context = build_open_deals_dataset(sample_bundle)
    scored = score_deals(open_deals, context)
    assert scored["priority_score"].between(0, 100).all()
    assert scored["why_now"].str.len().gt(0).all()
    assert scored["next_action"].str.len().gt(0).all()
    assert scored["score_breakdown"].map(lambda item: isinstance(item, dict) and "Historical win signal" in item).all()


def test_deterministic_ordering_on_ties(sample_bundle) -> None:
    open_deals, context = build_open_deals_dataset(sample_bundle)
    tied = pd.concat([open_deals.iloc[[0]], open_deals.iloc[[0]]], ignore_index=True)
    tied.loc[0, "opportunity_id"] = "T2"
    tied.loc[1, "opportunity_id"] = "T1"
    tied.loc[:, "estimated_revenue_impact"] = 1000
    tied.loc[:, "account"] = "Acme Health"
    tied.loc[:, "deal_stage"] = "Engaging"
    scored = score_deals(tied, context)
    assert scored["opportunity_id"].tolist() == ["T1", "T2"]


def test_missing_engage_date_stays_stable(sample_bundle) -> None:
    open_deals, _ = build_open_deals_dataset(sample_bundle)
    prospecting = open_deals.loc[open_deals["opportunity_id"] == "O2"].iloc[0]
    assert bool(prospecting["engage_date_missing"]) is True
    assert 0 <= prospecting["freshness_score"] <= 1


def test_empty_open_pipeline_returns_empty_frame(sample_bundle) -> None:
    sample_bundle.sales_pipeline.loc[:, "deal_stage"] = "Won"
    open_deals, context = build_open_deals_dataset(sample_bundle)
    scored = score_deals(open_deals, context)
    assert scored.empty
