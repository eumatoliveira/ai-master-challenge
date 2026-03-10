from __future__ import annotations

import pandas as pd
import streamlit as st

from lead_scorer.constants import COMPONENT_LABELS, DATA_DIR, SCREENSHOT_DIR
from lead_scorer.data import DatasetBundle, DatasetValidationError, load_bundled_dataset, load_uploaded_dataset
from lead_scorer.features import FeatureContext, build_open_deals_dataset
from lead_scorer.scoring import score_deals


st.set_page_config(
    page_title="Pipeline Intelligence",
    page_icon=":material/trending_up:",
    layout="wide",
)


CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap');
:root {
  --bg: #0a0e1a;
  --bg-soft: #131929;
  --card: rgba(19, 25, 41, 0.92);
  --border: #1e2d45;
  --ink: #e8eaed;
  --muted: #91a1b7;
  --primary: #00d4ff;
  --alert: #ff6b3d;
  --success: #00e676;
}
.stApp {
  background:
    radial-gradient(circle at top left, rgba(0, 212, 255, 0.12), transparent 22%),
    radial-gradient(circle at top right, rgba(255, 69, 0, 0.12), transparent 20%),
    linear-gradient(180deg, #0b1120 0%, var(--bg) 100%);
  color: var(--ink);
  font-family: "IBM Plex Sans", sans-serif;
}
h1, h2, h3, h4 {
  color: var(--ink);
}
.hero-card, .info-card, .alert-card, .simulation-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 1.2rem 1.3rem;
  box-shadow: 0 18px 45px rgba(0, 0, 0, 0.28);
}
.hero-kicker {
  color: var(--primary);
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-size: 0.78rem;
}
.hero-title {
  font-family: "DM Mono", monospace;
  font-size: 2.3rem;
  margin-bottom: 0.4rem;
}
.metric-card {
  background: linear-gradient(180deg, rgba(19,25,41,0.95), rgba(11,17,32,0.95));
  border: 1px solid var(--border);
  padding: 1rem;
  border-radius: 18px;
  min-height: 126px;
}
.metric-card h4 {
  margin: 0;
  font-size: 0.84rem;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.metric-card .value {
  margin-top: 0.45rem;
  font-family: "DM Mono", monospace;
  font-size: 1.8rem;
  font-weight: 500;
  color: var(--ink);
}
.metric-card .caption {
  margin-top: 0.35rem;
  color: var(--muted);
  font-size: 0.88rem;
}
.alert-card {
  border-left: 5px solid var(--alert);
}
.simulation-card {
  border-left: 5px solid var(--primary);
}
.deal-card {
  background: rgba(11, 17, 32, 0.92);
  border: 1px solid var(--border);
  border-left: 5px solid var(--primary);
  border-radius: 16px;
  padding: 1rem;
  min-height: 180px;
}
.deal-card h4 {
  margin-top: 0;
  margin-bottom: 0.35rem;
  color: var(--ink);
}
.deal-meta {
  color: var(--muted);
  font-size: 0.9rem;
  margin-bottom: 0.55rem;
}
.deal-score {
  font-family: "DM Mono", monospace;
  color: var(--primary);
  font-size: 1.3rem;
  margin-bottom: 0.45rem;
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def load_demo_bundle(data_dir: str) -> DatasetBundle:
    return load_bundled_dataset(data_dir)


@st.cache_data(show_spinner=False)
def build_scored_dataset(bundle: DatasetBundle) -> tuple[pd.DataFrame, FeatureContext]:
    open_deals, context = build_open_deals_dataset(bundle)
    return score_deals(open_deals, context), context


def _week_start_label(reference_date: pd.Timestamp) -> str:
    week_start = reference_date.normalize() - pd.Timedelta(days=int(reference_date.weekday()))
    return week_start.strftime("%d/%m/%Y")


def _pick_demo_agent(frame: pd.DataFrame) -> str | None:
    if frame.empty or "sales_agent" not in frame:
        return None
    counts = frame["sales_agent"].dropna().value_counts()
    if counts.empty:
        return None
    return str(counts.index[0])


def _render_hero(bundle: DatasetBundle, scored_deals: pd.DataFrame, context: FeatureContext) -> None:
    total_open = int(len(scored_deals))
    act_now = int((scored_deals["priority_band"] == "Act Now").sum()) if not scored_deals.empty else 0
    total_impact = float(scored_deals["estimated_revenue_impact"].sum()) if not scored_deals.empty else 0
    median_score = float(scored_deals["priority_score"].median()) if not scored_deals.empty else 0.0
    stale_threshold = max(context.median_won_cycle_days - 7, 0)
    stale_deals = int(scored_deals["age_days"].fillna(0).ge(stale_threshold).sum()) if not scored_deals.empty else 0
    week_label = _week_start_label(context.reference_date)

    st.markdown(
        f"""
        <div class="hero-card">
          <div class="hero-kicker">Pipeline Intelligence</div>
          <div class="hero-title">Semana de {week_label}</div>
          <p style="font-size:1.05rem; max-width:72ch;">
            Uma fila explicavel para segunda-feira de vendas. A pergunta operacional continua a mesma:
            <strong>qual deal merece energia agora, e qual ja esta consumindo foco demais?</strong>
          </p>
          <p style="margin-bottom:0; color:#91a1b7;">
            Use a fila para priorizar, o explainer para entender o score e a simulacao para mostrar em 10 segundos
            como um vendedor com carteira lotada deve comecar a semana.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    metric_columns = st.columns(4)
    metric_payload = [
        ("Open deals", f"{total_open:,}", "Deals em Prospecting e Engaging no snapshot atual."),
        ("High-priority deals", f"{act_now:,}", "Deals que ja cruzaram o threshold de acao imediata."),
        ("Median score", f"{median_score:.1f}", "Centro da fila depois do blend de score explicavel."),
        ("Impact proxy", f"${total_impact:,.0f}", "Proxy simples de impacto com preco do produto e fit da conta."),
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

    st.markdown(
        f"""
        <div class="alert-card">
          <strong>Monday warning.</strong> {stale_deals:,} deals ja passaram do ponto de alerta operacional
          ({stale_threshold} dias ou mais desde o engajamento, contra mediana historica de {context.median_won_cycle_days} dias para deals ganhos).
          O objetivo do scorer nao e ranquear tudo como urgente; e encurtar o campo de visao do vendedor.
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


def _render_filters(scored_deals: pd.DataFrame) -> pd.DataFrame:
    if scored_deals.empty:
        return scored_deals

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


def _table_view(frame: pd.DataFrame) -> pd.DataFrame:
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


def _render_priority_queue(frame: pd.DataFrame) -> None:
    st.subheader("Priority queue")
    if frame.empty:
        st.info("No open deals match the current filters.")
        return
    st.dataframe(
        _table_view(frame),
        use_container_width=True,
        hide_index=True,
        column_config={
            "Priority Score": st.column_config.NumberColumn(format="%.1f"),
            "Estimated Revenue Impact": st.column_config.NumberColumn(format="$%d"),
        },
    )


def _render_deal_explainer(frame: pd.DataFrame) -> None:
    st.subheader("Deal explainer")
    if frame.empty:
        st.info("Select broader filters to inspect an open deal.")
        return

    options = frame.apply(
        lambda row: f"#{row['queue_rank']} | {row['account']} | {row['product']} | {row['sales_agent']} | {row['priority_band']}",
        axis=1,
    )
    selection = st.selectbox("Deal", options.tolist(), index=0)
    selected_index = options.tolist().index(selection)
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


def _render_manager_view(frame: pd.DataFrame) -> None:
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


def _render_monday_brief(frame: pd.DataFrame, context: FeatureContext) -> None:
    st.subheader("Monday morning narrative")
    if frame.empty:
        st.info("No active deals after filters. Broaden the view to generate the Monday brief.")
        return

    focus_count = min(5, len(frame))
    focus_frame = frame.head(focus_count)
    focus_share = (
        float(focus_frame["estimated_revenue_impact"].sum()) / float(frame["estimated_revenue_impact"].sum())
        if float(frame["estimated_revenue_impact"].sum()) > 0
        else 0.0
    )
    alert_threshold = max(context.median_won_cycle_days - 7, 0)
    alert_count = int(frame["age_days"].fillna(0).ge(alert_threshold).sum())

    st.markdown(
        f"""
        <div class="simulation-card">
          <strong>Semana de {_week_start_label(context.reference_date)}</strong> - {len(frame):,} deals ativos neste recorte.
          Foque primeiro em {focus_count}. Eles concentram {focus_share:.1%} do impacto estimado desta fila e representam
          os melhores sinais relativos do snapshot atual.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="alert-card">
          <strong>Alerta operacional.</strong> {alert_count:,} deals ja cruzaram o limite de {alert_threshold} dias.
          Historicamente, deals ganhos fecharam em mediana de {context.median_won_cycle_days} dias. O sinal aqui nao e "trabalhe tudo";
          e "decida rapido onde insistir e onde parar de desperdiçar foco".
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.dataframe(
        _table_view(focus_frame),
        use_container_width=True,
        hide_index=True,
        column_config={
            "Priority Score": st.column_config.NumberColumn(format="%.1f"),
            "Estimated Revenue Impact": st.column_config.NumberColumn(format="$%d"),
        },
    )


def _render_demo_moment(frame: pd.DataFrame, context: FeatureContext) -> None:
    st.subheader("Demo moment")
    if frame.empty:
        st.info("No deals available for seller simulation.")
        return

    available_agents = sorted(frame["sales_agent"].dropna().unique().tolist())
    default_agent = _pick_demo_agent(frame)
    default_index = available_agents.index(default_agent) if default_agent in available_agents else 0
    selected_agent = st.selectbox("Seller simulation", available_agents, index=default_index)

    if st.button(f"🎬 Simulate seller Monday: {selected_agent}", use_container_width=True):
        st.session_state["demo_agent"] = selected_agent

    active_agent = st.session_state.get("demo_agent", selected_agent)
    rep_frame = frame.loc[frame["sales_agent"] == active_agent].copy().reset_index(drop=True)
    if rep_frame.empty:
        st.info("The selected seller has no deals in the current filter set.")
        return

    top_focus = rep_frame.head(3)
    top_share = (
        float(top_focus["estimated_revenue_impact"].sum()) / float(rep_frame["estimated_revenue_impact"].sum())
        if float(rep_frame["estimated_revenue_impact"].sum()) > 0
        else 0.0
    )
    hot_count = int((rep_frame["priority_score"] >= 70).sum())

    st.markdown(
        f"""
        <div class="simulation-card">
          <strong>Bom dia, {active_agent}.</strong> Voce tem {len(rep_frame):,} deals ativos.
          Hoje, comece por 3. Eles concentram {top_share:.1%} do impacto estimado da sua carteira filtrada.
          {hot_count} deals estao acima de 70 pontos no snapshot atual.
        </div>
        """,
        unsafe_allow_html=True,
    )

    deal_columns = st.columns(3)
    for column, (_, row) in zip(deal_columns, top_focus.iterrows()):
        column.markdown(
            f"""
            <div class="deal-card">
              <h4>{row['account']}</h4>
              <div class="deal-meta">{row['product']} | {row['deal_stage']} | rank #{row['queue_rank']}</div>
              <div class="deal-score">Score {row['priority_score']:.1f}</div>
              <p style="margin-bottom:0.45rem;"><strong>Why now:</strong> {row['why_now']}</p>
              <p style="margin-bottom:0;"><strong>Act next:</strong> {row['next_action']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_methodology(context: FeatureContext, frame: pd.DataFrame) -> None:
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

    open_agents = int(frame["sales_agent"].nunique()) if not frame.empty else 0
    avg_open_per_agent = (len(frame) / open_agents) if open_agents else 0.0
    average_won_value = 2360.91
    incremental_wins = len(frame) * 0.05
    estimated_lift = incremental_wins * average_won_value

    st.markdown("### ROI framing")
    st.markdown(
        f"""
        - Active sellers in this snapshot: `{open_agents}`
        - Average open deals per seller: `{avg_open_per_agent:.1f}`
        - Historical win rate on closed deals: `{context.global_win_rate:.1%}`
        - If prioritization improved conversion by 5 percentage points on the current open snapshot, that would mean roughly `{incremental_wins:.0f}` extra wins.
        - Using the historical average won deal value of `$2,361`, that implies about `${estimated_lift:,.0f}` of additional captured value on this snapshot basis.
        """
    )

    st.markdown("### Red team on the scoring logic")
    st.markdown(
        """
        - **Velocity bias**: the model rewards momentum and freshness, so genuinely strategic but slower deals may be underrated.
        - **Rep-history bias**: win priors help stability, but can still under-represent a strong newer rep with little history.
        - **Dataset snapshot risk**: this dataset contains an unusually old open pipeline, so freshness is directionally useful but should not be mistaken for a CRM-grade aging truth.
        """
    )


def _load_bundle_from_ui() -> DatasetBundle:
    st.sidebar.header("Data source")
    uploaded_files = st.sidebar.file_uploader(
        "Optional: upload the four challenge CSVs to override the bundled demo dataset.",
        type=["csv"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        try:
            return load_uploaded_dataset(uploaded_files)
        except DatasetValidationError as error:
            st.sidebar.error(str(error))
            st.stop()

    try:
        return load_demo_bundle(str(DATA_DIR))
    except DatasetValidationError as error:
        st.error(str(error))
        st.stop()


def main() -> None:
    bundle = _load_bundle_from_ui()
    scored_deals, context = build_scored_dataset(bundle)
    _render_hero(bundle, scored_deals, context)

    filtered_deals = _render_filters(scored_deals)

    tabs = st.tabs(["Overview", "Priority Queue", "Deal Explainer", "Manager View", "Methodology"])
    with tabs[0]:
        _render_monday_brief(filtered_deals, context)
        st.write("")
        _render_demo_moment(filtered_deals, context)
        st.write("")
        _render_priority_queue(filtered_deals.head(10))
    with tabs[1]:
        _render_priority_queue(filtered_deals)
    with tabs[2]:
        _render_deal_explainer(filtered_deals)
    with tabs[3]:
        _render_manager_view(filtered_deals)
    with tabs[4]:
        _render_methodology(context, filtered_deals)

    screenshot_files = sorted(path.name for path in SCREENSHOT_DIR.glob("*.png"))
    if screenshot_files:
        st.sidebar.caption("Included screenshots: " + ", ".join(screenshot_files))


if __name__ == "__main__":
    main()
