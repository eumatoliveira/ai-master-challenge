from __future__ import annotations

import pandas as pd
import streamlit as st

from lead_scorer.constants import DATA_DIR, SCREENSHOT_DIR
from lead_scorer.data import DatasetBundle, DatasetValidationError, load_bundled_dataset, load_uploaded_dataset
from lead_scorer.features import FeatureContext, build_open_deals_dataset
from lead_scorer.scoring import score_deals
from ui.explainer import render_deal_explainer
from ui.filters import render_filters
from ui.hero import render_hero
from ui.manager import render_manager_view
from ui.methodology import render_methodology
from ui.queue import render_priority_queue
from ui.styles import CUSTOM_CSS


# EN: Configure the page first so the app opens with the intended product framing.
# PT: Configuramos a pagina primeiro para a app abrir com a cara de produto esperada.
st.set_page_config(
    page_title="Lead Scorer",
    page_icon=":material/trending_up:",
    layout="wide",
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def load_demo_bundle(data_dir: str) -> DatasetBundle:
    # EN: Cache the bundled dataset so the demo path feels instant.
    # PT: Faz cache do dataset embutido para o caminho de demo parecer imediato.
    return load_bundled_dataset(data_dir)


@st.cache_data(show_spinner=False)
def build_scored_dataset(bundle: DatasetBundle) -> tuple[pd.DataFrame, FeatureContext]:
    # EN: Keep scoring separate from rendering so the business logic stays testable.
    # PT: Mantem o scoring separado da renderizacao para a logica de negocio continuar testavel.
    open_deals, context = build_open_deals_dataset(bundle)
    return score_deals(open_deals, context), context


def _load_bundle_from_ui() -> DatasetBundle:
    st.sidebar.header("Data source")
    uploaded_files = st.sidebar.file_uploader(
        "Optional: upload the four challenge CSVs to override the bundled demo dataset.",
        type=["csv"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        # EN: Uploaded files intentionally override local data so reviewers can test other inputs.
        # PT: O upload sobrescreve o dado local de proposito para o reviewer testar outros insumos.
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


def _render_tabs(filtered_deals: pd.DataFrame, context: FeatureContext) -> None:
    tabs = st.tabs(["Overview", "Priority Queue", "Deal Explainer", "Manager View", "Methodology"])
    with tabs[0]:
        st.subheader("30-second walkthrough")
        st.markdown(
            """
            1. Start with the top of the queue to see which open deals deserve attention.
            2. Open one deal to understand the score breakdown and the recommended next action.
            3. Open the manager view to identify coaching or load-balancing opportunities.
            """
        )
        render_priority_queue(filtered_deals.head(10))
    with tabs[1]:
        render_priority_queue(filtered_deals)
    with tabs[2]:
        render_deal_explainer(filtered_deals)
    with tabs[3]:
        render_manager_view(filtered_deals)
    with tabs[4]:
        render_methodology(context)


def _render_screenshot_note() -> None:
    screenshot_files = sorted(path.name for path in SCREENSHOT_DIR.glob("*.png"))
    if screenshot_files:
        st.sidebar.caption("Included screenshots: " + ", ".join(screenshot_files))


def main() -> None:
    bundle = _load_bundle_from_ui()
    scored_deals, context = build_scored_dataset(bundle)
    render_hero(bundle, scored_deals, context)

    # EN: Every view reads from the same filtered frame to avoid contradictory queue counts.
    # PT: Toda visao le o mesmo dataframe filtrado para evitar contagens contraditorias na fila.
    filtered_deals = render_filters(scored_deals)
    _render_tabs(filtered_deals, context)
    _render_screenshot_note()


if __name__ == "__main__":
    main()
