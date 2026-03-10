"""Hero section rendering."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from lead_scorer.data import DatasetBundle
from lead_scorer.features import FeatureContext


def render_hero(bundle: DatasetBundle, scored_deals: pd.DataFrame, context: FeatureContext) -> None:
    total_open = int(len(scored_deals))
    act_now = int((scored_deals["priority_band"] == "Act Now").sum()) if not scored_deals.empty else 0
    total_impact = float(scored_deals["estimated_revenue_impact"].sum()) if not scored_deals.empty else 0
    median_score = float(scored_deals["priority_score"].median()) if not scored_deals.empty else 0.0

    st.markdown(
        """
        <div class="hero-card">
          <div class="hero-kicker">Lead Scorer Challenge Submission</div>
          <h1>Lead Scorer</h1>
          <p style="font-size:1.06rem; max-width: 70ch;">
            An explainable prioritization app for sellers. It answers one operational question in seconds:
            <strong>which open deal should I attack now, and why?</strong>
          </p>
          <p style="margin-bottom:0; color:#5f695f;">
            Start with the <strong>Overview</strong> tab, inspect the ranked queue, then open a single deal to see the score breakdown and next action.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    metric_columns = st.columns(4)
    metric_payload = [
        ("Open deals in queue", f"{total_open:,}", "Only Prospecting and Engaging deals are scored."),
        ("Act Now deals", f"{act_now:,}", "High-priority deals that deserve immediate rep attention."),
        ("Median priority score", f"{median_score:.1f}", "Center of the current queue after applying all filters."),
        ("Estimated revenue impact", f"${total_impact:,.0f}", "Simple impact proxy using product price and account fit."),
    ]
    for column, (title, value, caption) in zip(metric_columns, metric_payload):
        column.markdown(
            f"""
            <div class="metric-card">
              <h4>{title}</h4>
              <div class="value">{value}</div>
              <div class="caption">{caption}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    source_message = f"Ready to run with {bundle.source_label.lower()}."
    if bundle.source_label.startswith("Uploaded"):
        st.success(source_message)
    else:
        st.info(source_message)

    if bundle.warnings:
        st.warning("Data quality notes: " + " ".join(bundle.warnings[:3]))

    st.caption(
        f"Reference date for aging logic: {context.reference_date.date()} | "
        f"Historical closed deals used for win priors: {context.historical_deals:,}"
    )
