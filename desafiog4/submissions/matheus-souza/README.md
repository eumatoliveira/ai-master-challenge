# Submission - Matheus R. O. Souza - Challenge 003

## Sobre mim

- Nome: Matheus R. O. Souza
- LinkedIn: adicionar URL do perfil antes do PR
- Challenge escolhido: Challenge 003 - Lead Scorer

## Executive Summary

Construi uma ferramenta funcional de priorizacao comercial sobre o dataset real do challenge, com interface em Streamlit, scoring explicavel e filtros por vendedor, manager e regiao. A solucao transforma `sales_pipeline.csv` em uma fila acionavel de deals abertos, indo alem de "ordenar por valor" ao combinar historico de vitoria, estagio, fit de conta, aging e capacidade de foco do vendedor. A principal recomendacao e adotar essa heuristica explicavel como baseline operacional imediato e so depois comparar contra modelos supervisionados.

## Solucao

O pacote esta em [`solution`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution):

- App Streamlit: [`app.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/app.py)
- Motor de scoring: [`lead_scorer`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer)
- Dataset real embutido: [`data`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/data)
- Testes: [`tests`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/tests)
- Resultados de referencia: [`results/top_priority_deals.csv`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/results/top_priority_deals.csv) e [`results/manager_summary.csv`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/results/manager_summary.csv)

## Principios de engenharia aplicados ao codigo real

Eu nao quis deixar esta submissao no nivel de "segui Clean Code". O objetivo foi mostrar onde os principios aparecem de fato no codigo entregue:

- Clean Code / DRY: pesos, bandas e sinais centrais vivem em [`solution/lead_scorer/constants.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/constants.py), nao espalhados pela UI.
- Clean Architecture, na medida certa para o challenge: UI em [`solution/app.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/app.py), validacao de dados em [`solution/lead_scorer/data.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/data.py), features em [`solution/lead_scorer/features.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/features.py) e scoring em [`solution/lead_scorer/scoring.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/scoring.py).
- Domain-Driven Design: nomes como `historical_win_signal`, `priority_band`, `why_now` e `next_action` falam a lingua de RevOps, nao de abstracoes genericas.
- Monolith first: a decisao foi manter um monolito modular e registrar isso explicitamente no ADR, em vez de fingir maturidade com microservicos prematuros.

Documentos de apoio:

- [`docs/engineering/ENGINEERING_PRINCIPLES_APPLIED.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/engineering/ENGINEERING_PRINCIPLES_APPLIED.md)
- [`docs/architecture/adr/ADR-001-monolith-vs-microservices.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/architecture/adr/ADR-001-monolith-vs-microservices.md)
- [`docs/reports/APP_REPORT.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/reports/APP_REPORT.md)

### Como rodar

```bash
cd submissions/matheus-souza/solution
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### Como testar

```bash
cd submissions/matheus-souza/solution
python -m pytest
```

## Abordagem

Comecei pelo problema operacional, nao pelo modelo: o vendedor precisa abrir o pipeline na segunda-feira e decidir onde focar. A partir disso, escolhi uma solucao local-first, com UX simples e explainability forte. Usei `sales_pipeline.csv` como fato central, enriqueço com contas, produtos e times, calculo sinais heuristicos explicaveis e devolvo uma fila priorizada com `priority_score`, `priority_band`, `estimated_revenue_impact`, `why_now` e `next_action`.

## Resultados / Findings

- A solucao roda com o dataset real empacotado e tambem aceita upload manual dos 4 CSVs.
- O pipeline aberto observado no dataset gera uma fila priorizada somente com deals `Prospecting` e `Engaging`.
- O app entrega visao operacional para vendedor e resumo gerencial por manager/regiao.
- Testes automatizados cobrem smoke load, validacao de schema, ranking, ordenacao deterministica e edge cases.
- Artefatos gerados:
  - [`solution/results/top_priority_deals.csv`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/results/top_priority_deals.csv)
  - [`solution/results/manager_summary.csv`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/results/manager_summary.csv)

## Recomendacoes

1. Colocar esta heuristica explicavel como baseline de priorizacao para uso imediato do time comercial.
2. Medir adocao por vendedor e comparar se a fila reduz tempo gasto em deals de baixa chance.
3. So depois disso, testar modelo supervisionado como camada comparativa, nao como substituicao imediata.
4. Se a ferramenta ganhar usuarios reais, adicionar feedback loop, observabilidade e configuracao de pesos por RevOps.

## Limitacoes

- Nao ha write-back para CRM.
- O score e heuristico e nao foi calibrado contra conversao futura com holdout formal.
- Nao ha dados de atividade comercial, entao o modelo nao captura follow-ups, multithreading ou sinais de intencao recentes.
- O pacote ainda depende de execucao local; nao ha deploy compartilhado nesta versao.
- Screenshots finais da app podem ser adicionados antes do PR para reforcar a demo.

## Process Log - Como usei IA

O process log completo esta em [`process-log/PROCESS.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/process-log/PROCESS.md). Resumo:

### Ferramentas usadas

| Ferramenta | Para que usei |
|---|---|
| Codex / GPT-5 | Estruturar a solucao, codar a app, escrever testes e reorganizar a submissao |
| Python + pandas | Preparacao dos dados, joins, feature engineering e geracao de artefatos CSV |
| Streamlit | Interface funcional para o vendedor |
| pytest | Validacao da logica critica |

### Workflow

1. Explorei os artefatos disponiveis e confirmei o schema real do dataset.
2. Defini a solucao como ferramenta de priorizacao explicavel, nao como notebook ou black-box ML.
3. Implementei loaders, validacao de schema, engenharia de features, scoring e explicacoes.
4. Construí a interface com fluxo de demo imediato usando `./data`.
5. Adicionei testes e gerei resultados de referencia.
6. Reorganizei tudo no formato de submissao exigido pelo challenge.

### Onde a IA errou e como corrigi

- A exploracao inicial assumiu que o pacote ja existia no workspace; na pratica ele nao estava montado e precisei reconstruir a solucao em disco.
- A primeira tentativa de patch foi grande demais para o ambiente; quebrei a implementacao em blocos menores.
- A primeira limpeza de warnings do pandas introduziu regressao de dtype nas datas; corrigi usando `assign` e reexecutei a suite.

### O que eu adicionei que a IA sozinha nao faria

- Escolha consciente de explainability acima de complexidade de modelagem.
- Ajuste do scoring para refletir uso real do vendedor e nao so performance estatistica abstrata.
- Reenquadramento do pacote para o formato de submissao do G4, com process log, docs e artefatos de prova.

### Evidencias

- Narrativa escrita: [`process-log/PROCESS.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/process-log/PROCESS.md)
- Git history: usar os commits desta branch no PR final
- Artefatos gerados: arquivos em [`solution/results`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/results)

## Arquitetura e prompts

- Historico de prompts e direcao arquitetural: [`docs/context/PROMPT_HISTORY.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/context/PROMPT_HISTORY.md)
- Prompt mestre reutilizavel para arquitetura e producao: [`docs/context/PROMPT_MASTER_UNIFICADO.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/context/PROMPT_MASTER_UNIFICADO.md)
- Nota sobre a workspace local de IA: [`docs/context/DEVAIOS_FOLDER_NOTE.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/context/DEVAIOS_FOLDER_NOTE.md)

## Estrutura da submissao

Organizei as pastas seguindo principios praticos de livros classicos:

- `solution/`: codigo executavel e dados necessarios para rodar a demo. Inspirado em Clean Architecture: runtime separado de evidencias e contexto.
- `docs/architecture/`: decisoes estruturais e ADRs. Inspirado em Sam Newman e Martin Fowler: registrar trade-offs, nao esconder arquitetura em conversa.
- `docs/engineering/`: principios aplicados, assumptions e trade-offs. Inspirado em Clean Code, Pragmatic Programmer e Ousterhout: conhecimento em um lugar.
- `docs/context/`: contexto de prompt, workspace auxiliar e rastreabilidade de como a IA foi usada.
- `docs/reports/`: relatorios consolidados para leitura rapida de revisor.
- `process-log/`: narrativa do processo.
- `process-log/evidence/`: provas externas do processo, como screenshots e exports.
- `process-log/templates/`: moldes reutilizaveis, sem misturar com evidencia real.

Submissao preparada em: 2026-03-09
