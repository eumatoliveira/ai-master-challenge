import pandas as pd
import json
import os
from pathlib import Path
from scorer import generate_lead_score
from datetime import datetime

def run_batch_scoring():
    print("Iniciando Pipeline de Qualificação em Batch (RevOps B2B)...")
    
    # Pathing
    root_dir = Path(__file__).parent.parent.parent.parent
    data_dir = root_dir / "data"
    results_dir = Path(__file__).parent.parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = results_dir / "sample_scores.csv"
    
    print("Carregando bases reais CRM...")
    
    # Carregando os datasets
    accounts_df = pd.read_csv(data_dir / "accounts.csv", sep=",")
    pipeline_df = pd.read_csv(data_dir / "sales_pipeline.csv", sep=",")
    products_df = pd.read_csv(data_dir / "products.csv", sep=",")
    
    print(f"Total Oportunidades no Pipeline Base: {len(pipeline_df)}")
    
    # Filtrar apenas oportunidades abertas (Prospecting ou Engaging)
    ativos_df = pipeline_df[pipeline_df["deal_stage"].isin(["Prospecting", "Engaging"])]
    print(f"Buscando as Oportunidades Ativas: {len(ativos_df)} na fila")
    
    # Join para enriquecer os dados antes de jogar na IA
    merged_df = ativos_df.merge(accounts_df, on="account", how="left")
    merged_df = merged_df.merge(products_df, on="product", how="left")
    
    # Limitamos as 15 primeiras amostras p/ não estourar creditos ou demorar
    sample_df = merged_df.head(15).copy()
    
    results_list = []
    
    # Valida apiKey
    if not os.getenv("OPENAI_API_KEY"):
        print("[ERRO FATAL] Vc precisa definir OPENAI_API_KEY no terminal! Ex: \n-> $env:OPENAI_API_KEY=\"sk-...\"")
        return
        
    for idx, row in sample_df.iterrows():
        print(f"| Analisando Deal ID {row['opportunity_id']} - Conta: {row['account']} ({row['sector']}) ...")
        
        # O agente formata os dados limpos textuais pro LLM
        lead_context = (
            f"ID da Oportunidade: {row['opportunity_id']}\\n"
            f"Vendedor(a) na Ponta: {row['sales_agent']}\\n"
            f"Produto em Vista: {row['product']} (Preço Tabela: ${row.get('sales_price', 'N/A')})\\n"
            f"Estágio da Oportunidade: {row['deal_stage']}\\n"
            f"Data Engajamento Inicial: {row['engage_date']}\\n"
            f"--- DADOS DA CONTA ---\\n"
            f"Empresa: {row['account']}\\n"
            f"Receita Anual Estimada: ${row.get('revenue', '0')} Mi\\n"
            f"Qtd Funcionários: {row.get('employees', '0')}\\n"
            f"Setor Econômico: {row.get('sector', 'Unknown')}\\n"
            f"Sede: {row.get('office_location', 'N/A')}"
        )
        
        score_json = generate_lead_score(lead_context)
        
        # Faz um Flatten do JSON no Dataframe
        row_out = row.to_dict()
        row_out["G4_SCORE_TOTAL"] = score_json.get("score")
        row_out["ICP_FIT"] = score_json.get("fit_score")
        row_out["INTENT"] = score_json.get("intent_score")
        row_out["TIMING"] = score_json.get("timing_score")
        row_out["REASONING"] = score_json.get("reasoning")
        row_out["RECOM_ACTION"] = score_json.get("recommended_action")
        
        results_list.append(row_out)
        
    out_df = pd.DataFrame(results_list)
    out_df.to_csv(output_file, index=False)
    print(f"\\n[SUCESSO] Gerado arquivo de saída otimizado do Batch em: \\n -> {output_file.absolute()}")

if __name__ == "__main__":
    run_batch_scoring()

