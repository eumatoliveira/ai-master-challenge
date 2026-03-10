"""Deal explainer rendering."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render_deal_explainer(frame: pd.DataFrame) -> None:
    st.subheader("Deal explainer")
    if frame.empty:
        st.info("Select broader filters to inspect an open deal.")
        return

    options = frame.apply(
        lambda row: f"#{row['queue_rank']} | {row['account']} | {row['product']} | {row['sales_agent']} | {row['priority_band']}",
        axis=1,
    )
    option_labels = options.tolist()
    selection = st.selectbox("Deal", option_labels, index=0)
    selected_index = option_labels.index(selection)
    row = frame.iloc[selected_index]

    left, right = st.columns([1.35, 1])
    with left:
        st.markdown(
            f"""
            <div class="info-card">
              <h3 style="margin-top:0;">{row['account']} | {row['product']}</h3>
              <p style="margin-bottom:0.45rem;"><strong>Priority score:</strong> {row['priority_score']:.1f} ({row['priority_band']})</p>
              <p style="margin-bottom:0.45rem;"><strong>Why now:</strong> {row['why_now']}</p>
              <p style="margin-bottom:0.45rem;"><strong>Next action:</strong> {row['next_action']}</p>
              <p style="margin-bottom:0;"><strong>Estimated revenue impact:</strong> ${row['estimated_revenue_impact']:,.0f}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        breakdown = pd.DataFrame(
            {"Component": list(row["score_breakdown"].keys()), "Component Score": list(row["score_breakdown"].values())}
        )
        st.dataframe(
            breakdown,
            use_container_width=True,
            hide_index=True,
            column_config={"Component Score": st.column_config.NumberColumn(format="%d")},
        )

    metadata_columns = st.columns(4)
    metadata_columns[0].metric("Sales agent", row["sales_agent"])
    metadata_columns[1].metric("Manager", row["manager"])
    metadata_columns[2].metric("Region", row["regional_office"])
    metadata_columns[3].metric("Stage", row["deal_stage"])
