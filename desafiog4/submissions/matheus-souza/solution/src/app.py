import streamlit as st
import pandas as pd
from pathlib import Path
import os

st.set_page_config(page_title="G4 Lead Scorer Dashboard", layout="wide", page_icon="⚡")

# Custom CSS for a better look
st.markdown("""
<style>
    .metric-card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #3b82f6;
        color: white;
    }
    .metric-card h3 {
        margin: 0;
        font-size: 14px;
        color: #94a3b8;
    }
    .metric-card h2 {
        margin: 5px 0 0 0;
        font-size: 28px;
    }
</style>
""", unsafe_allow_html=True)

st.title("⚡ Priority Queue - Lead Scorer")
st.markdown("Bem-vindo ao Dashboard de Priorização. Aqui estão as oportunidades na sua fila, ordernadas inteligentemente pela nossa IA por propensão de fechamento.")

@st.cache_data
def load_data():
    root_dir = Path(__file__).parent.parent
    file_path = root_dir / "results" / "sample_scores.csv"
    
    if file_path.exists():
        df = pd.read_csv(file_path)
        # Sort by score descending to push best leads to the top
        if "G4_SCORE_TOTAL" in df.columns:
            df = df.sort_values(by="G4_SCORE_TOTAL", ascending=False)
        return df
    else:
        return None

df = load_data()

if df is not None and not df.empty:
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f'<div class="metric-card"><h3>DEALS ANALISADOS</h3><h2>{len(df)}</h2></div>', unsafe_allow_html=True)
    with col2:
        call_now_count = len(df[df.get("RECOM_ACTION", "") == "CALL_NOW"])
        st.markdown(f'<div class="metric-card" style="border-left-color: #ef4444;"><h3>AÇÕES URGENTES (CALL NOW)</h3><h2>{call_now_count}</h2></div>', unsafe_allow_html=True)
    with col3:
        avg_score = df["G4_SCORE_TOTAL"].mean() if "G4_SCORE_TOTAL" in df.columns else 0
        st.markdown(f'<div class="metric-card" style="border-left-color: #10b981;"><h3>SCORE MÉDIO</h3><h2>{avg_score:.1f}</h2></div>', unsafe_allow_html=True)
        
    st.divider()
    
    # Exibir filtros básicos
    st.subheader("📋 Fila de Oportunidades Priorizada")
    
    # Criar uma view limpa para o vendedor
    view_columns = ["opportunity_id", "account", "deal_stage", "G4_SCORE_TOTAL", "RECOM_ACTION", "REASONING"]
    available_cols = [c for c in view_columns if c in df.columns]
    
    if available_cols:
        display_df = df[available_cols].copy()
        
        # Colorir o Score
        st.dataframe(
            display_df,
            column_config={
                "opportunity_id": "Deal ID",
                "account": "Conta",
                "deal_stage": "Estágio",
                "G4_SCORE_TOTAL": st.column_config.ProgressColumn(
                    "AI Score",
                    help="Propensão de Fechamento Baseado no ICP",
                    format="%d",
                    min_value=0,
                    max_value=100,
                ),
                "RECOM_ACTION": st.column_config.TextColumn("Ação Sugerida"),
                "REASONING": "Racional da IA"
            },
            hide_index=True,
            use_container_width=True,
            height=400
        )
    else:
        st.dataframe(df, use_container_width=True)

else:
    st.warning("⚠️ Nenhum dado encontrado no repositório local.")
    st.info("Para gerar as pontuações do CRM, execute primeiro o Batch Mode rodando o script: `python src/batch.py`")

