# Processo de Decisão - AI Lead Scorer (G4 Educação)

## Fase 1 — Diagnóstico

**Qual o problema real de um time de vendas sem lead scorer?**
O maior gargalo de um time de vendas é o tempo desperdiçado em leads frios ou desqualificados. SDRs e Closers (Account Executives) que trabalham sem um critério de priorização tratam todas as oportunidades com o mesmo nível de esforço, o que despenca a conversão global e infla o CAC (Custo de Aquisição de Cliente).

**O que um lead scorer precisa classificar?**
Um bom lead scorer visa balancear a matemática da venda B2B cruzando:
1. **Fit**: A empresa tem o porte desejado (ex: 50 a 500 funcionários)? O decisor está na mesa (C-Level/Fundador)?
2. **Intent**: Há sinais de que estão buscando solução agora? Eles interagem com materiais ou demos?
3. **Timing**: Há um evento catalisador ou janelas orçamentárias que justifiquem fechar hoje e não ano que vem?

**Onde a IA agrega valor aqui que a planilha "convencional" não agrega?**
Uma planilha convencional, ou mesmo um modelo linear tradicional, dependem que cada célula já venha padronizada. A IA Generativa atua desestruturando dados ricos — ex: "CEO e fundadora da rede local X" ou "passou 2 horas na página de case study". A IA cruza semântica do cargo, detecta intenção subliminar textualmente e abstrai heurísticas complexas em puro Raciocínio (Reasoning) sem ter que codar 5.000 regex e dezenas de `if/else`.

## Fase 2 — Arquitetura da Solução

O fluxo de arquitetura desenhado segue um padrão de **Pipeline Baseado em LLM**.

`Lead Input (nome, empresa, cargo, origem)` -> `Enrichment Layer (detecção de escopo)` -> `LLM Scoring Engine (OpenAI + Strict Schema)` -> `JSON Output Determínistico` -> `Inteface Streamlit / CSV Bulk Run`

## Critérios de Qualidade Adotados
Por que devolvemos JSON estrito via `pydantic` com a OpenAI e não um "texto corrido" bonito? 
Porque essa ferramenta só tem valor no RevOps real se conseguir plugar direto num CRM via Webhook ou automação Python / Zapier sem fricção na leitura.

## Iterações de Prompt Documentadas
- **Log Tentativa 1**: Inicialmente o prompt pedia apenas pra IA dar um score e justificar. A IA era leniente demais, dando score 85 para "estagiário do Itaú". 
  - Correção imposta: A IA é cega para a marca se o cargo for nulo em poder de decisão. 
- **Log Tentativa 2**: Adição de "recommended_action". Às vezes o LLM respondia ACTION: LIGUE AGORA. 
  - Correção imposta na engine: Exigi esquemas no formato Pydantic para prender a resposta aos literais "DISQUALIFY | NURTURE | CALL_NOW".
