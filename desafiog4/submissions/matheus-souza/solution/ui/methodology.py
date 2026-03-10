"""Methodology rendering."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from lead_scorer.constants import COMPONENT_LABELS
from lead_scorer.features import FeatureContext


def render_methodology(context: FeatureContext) -> None:
    st.subheader("Scoring methodology")
    methodology = pd.DataFrame(
        {
            "Component": list(COMPONENT_LABELS.values()),
            "Weight": ["30%", "23%", "20%", "15%", "12%"],
            "What it means": [
                "Smoothed win priors by rep, manager, region, product, series and sector.",
                "Engaging deals receive a higher momentum signal than Prospecting deals.",
                "Larger and more established accounts receive a stronger fit score.",
                "Deals older than the typical won cycle lose points, but not enough to dominate.",
                "Reps with fewer open deals get a modest capacity bonus.",
            ],
        }
    )
    st.dataframe(methodology, use_container_width=True, hide_index=True)
    st.caption(
        f"Current median won cycle: {context.median_won_cycle_days} days | "
        f"Global historical win rate: {context.global_win_rate:.1%}"
    )
