import os
import json
from pydantic import BaseModel, Field
from openai import OpenAI

class LeadScoreResponse(BaseModel):
    score: int = Field(description="Pontuação final consolidada de 0 a 100")
    fit_score: int = Field(description="Qualidade do fit empresarial e cargo com o ICP (0-40 pontos)")
    intent_score: int = Field(description="Sinais de intenção de compra ou engajamento atual (0-40 pontos)")
    timing_score: int = Field(description="Momento ideal para abordagem baseado em sinais de verba/urgência (0-20 pontos)")
    reasoning: str = Field(description="Explicação do racional em exatamente 2 frases")
    recommended_action: str = Field(description="Ação sugerida estritamente igual a: DISQUALIFY, NURTURE, ou CALL_NOW")

SCORING_PROMPT = """
Você é o motor de score e inteligência de vendas B2B para o fluxo do G4 Educação.
Analise os dados do lead oriundos do nosso CRM, sem ser enviesado por discursos bonitos. Use a tabela-verdade do ICP para priorizar.

[CONTEXTO DE NEGÓCIO E ICP IDEAL]:
- Alvo Preferencial: Empresas atuantes no Brasil ou EUA.
- Tamanho: 50 a 500 funcionários (PMEs avançadas). Receita coerente com o tamanho.
- Estágio de Compra (Deal Stage): "Engaging" indica maior propensão a fechar no curto prazo comparado a "Prospecting".
- Ticket Size (Close Value): Produtos de maior valor agregado (ex: GTXPro) com receita recorrente são muito valiosos se a empresa tiver porte para pagá-los.

Sua missão é dar foco aos vendedores. Use as heurísticas acima em conjunto com a sua inteligência.

CRITÉRIOS DE AVALIAÇÃO OBRIGATÓRIOS:
1. Se a empresa tem menos de 10 funcionários e baixa receita, puxe a nota (fit_score) para perto de zero e acuse ação DISQUALIFY. Não importa se ela parece engajada.
2. Deals no estágio "Engaging" com empresas dentro do ICP (ex: tech, services, grandes varejos) recebem maior intent_score.
3. Considere que o vendedor tem tempo escasso. A ação CALL_NOW só deve ir para contas perfeitamente engajadas e com verba clara.

DADOS DO LEAD (CRM PIPELINE + ACCOUNT ENRICHMENT):
{lead_data}
"""

def generate_lead_score(lead_data: str) -> dict:
    """
    Motor núcleo: recebe uma string ou json com info de um lead,
    inicia requisição com Structured Outputs do gpt-4o-mini
    e volta um dict garantindo o schema de pontuação e as ações da CRM. 
    """
    # Usa a chave da variável de ambiente. Requer OpenAI >= 1.x
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "no-key"))
    
    try:
        response = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system", 
                    "content": "Você é um agente Data-Driven. Ignore alucinações. Volte os dados estritamente acoplados ao schema pedido."
                },
                {
                    "role": "user", 
                    "content": SCORING_PROMPT.format(lead_data=lead_data)
                },
            ],
            response_format=LeadScoreResponse,
            temperature=0.1,  # Baixa temperatura para maximizar determinismo nos scores
        )
        
        # O parse nativo da API em pydantic nos garante as chaves certas
        return response.choices[0].message.parsed.model_dump()
        
    except Exception as e:
        # Fallback de SRE: se a API estourar, retornar um objeto limpo em vez de estourar a fila da CRM
        return {
            "score": 0,
            "fit_score": 0,
            "intent_score": 0,
            "timing_score": 0,
            "reasoning": f"Erro de validação ou falta do Token de API no sistema. {str(e)}",
            "recommended_action": "DISQUALIFY"
        }
