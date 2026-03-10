"""Manager summary rendering."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render_manager_view(frame: pd.DataFrame) -> None:
    st.subheader("Manager view")
    if frame.empty:
        st.info("Manager summary is empty for the active filters.")
        return

    summary = (
        frame.groupby(["manager", "regional_office"], dropna=False)
        .agg(
            open_deals=("opportunity_id", "count"),
            avg_priority_score=("priority_score", "mean"),
            act_now_deals=("priority_band", lambda series: int((series == "Act Now").sum())),
            est_revenue_impact=("estimated_revenue_impact", "sum"),
        )
        .reset_index()
        .sort_values(["avg_priority_score", "est_revenue_impact"], ascending=[False, False])
    )
    st.dataframe(
        summary.rename(
            columns={
                "manager": "Manager",
                "regional_office": "Region",
                "open_deals": "Open Deals",
                "avg_priority_score": "Avg Priority Score",
                "act_now_deals": "Act Now Deals",
                "est_revenue_impact": "Estimated Revenue Impact",
            }
        ),
        use_container_width=True,
        hide_index=True,
        column_config={
            "Avg Priority Score": st.column_config.NumberColumn(format="%.1f"),
            "Estimated Revenue Impact": st.column_config.NumberColumn(format="$%d"),
        },
    )
    st.bar_chart(summary.set_index("manager")["avg_priority_score"], use_container_width=True)
