"""Shared filter controls."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render_filters(scored_deals: pd.DataFrame) -> pd.DataFrame:
    if scored_deals.empty:
        return scored_deals

    # EN: One shared filter layer keeps every tab numerically consistent.
    # PT: Uma camada unica de filtros mantem todas as abas numericamente consistentes.
    st.subheader("Filters")
    filter_columns = st.columns(3)
    sales_agents = ["All"] + sorted(scored_deals["sales_agent"].dropna().unique().tolist())
    managers = ["All"] + sorted(scored_deals["manager"].dropna().unique().tolist())
    regions = ["All"] + sorted(scored_deals["regional_office"].dropna().unique().tolist())

    selected_agent = filter_columns[0].selectbox("Sales agent", sales_agents, index=0)
    selected_manager = filter_columns[1].selectbox("Manager", managers, index=0)
    selected_region = filter_columns[2].selectbox("Regional office", regions, index=0)

    filtered = scored_deals.copy()
    if selected_agent != "All":
        filtered = filtered.loc[filtered["sales_agent"] == selected_agent]
    if selected_manager != "All":
        filtered = filtered.loc[filtered["manager"] == selected_manager]
    if selected_region != "All":
        filtered = filtered.loc[filtered["regional_office"] == selected_region]
    return filtered.reset_index(drop=True)
