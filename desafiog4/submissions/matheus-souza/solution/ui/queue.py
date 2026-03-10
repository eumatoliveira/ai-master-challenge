"""Priority queue rendering helpers."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def table_view(frame: pd.DataFrame) -> pd.DataFrame:
    display_columns = [
        "queue_rank",
        "opportunity_id",
        "account",
        "product",
        "sales_agent",
        "manager",
        "regional_office",
        "deal_stage",
        "priority_score",
        "priority_band",
        "estimated_revenue_impact",
        "why_now",
        "next_action",
    ]
    return frame.loc[:, display_columns].rename(
        columns={
            "queue_rank": "Rank",
            "opportunity_id": "Opportunity",
            "account": "Account",
            "product": "Product",
            "sales_agent": "Sales Agent",
            "manager": "Manager",
            "regional_office": "Region",
            "deal_stage": "Stage",
            "priority_score": "Priority Score",
            "priority_band": "Priority Band",
            "estimated_revenue_impact": "Estimated Revenue Impact",
            "why_now": "Why Now",
            "next_action": "Next Action",
        }
    )


def render_priority_queue(frame: pd.DataFrame) -> None:
    st.subheader("Priority queue")
    if frame.empty:
        st.info("No open deals match the current filters.")
        return
    st.dataframe(
        table_view(frame),
        use_container_width=True,
        hide_index=True,
        column_config={
            "Priority Score": st.column_config.NumberColumn(format="%.1f"),
            "Estimated Revenue Impact": st.column_config.NumberColumn(format="$%d"),
        },
    )
