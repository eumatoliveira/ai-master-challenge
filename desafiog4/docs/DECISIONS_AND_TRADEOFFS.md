# Lead Scorer - Decisions and Trade-offs

## Resumo executivo PT-BR

Esta submissao foi pensada para parecer um produto interno plausivel, nao um exercicio academico. A decisao principal foi construir uma ferramenta local, explicavel e de atrito baixo para demo: dataset empacotado, Streamlit para execucao imediata e um score orientado a priorizacao comercial.

Se eu tivesse otimizado apenas para "mais modelagem", teria feito notebook ou modelo black-box. Preferi otimizar para **usabilidade, explicabilidade e entrega convincente** dentro do tempo de challenge.

## 1. Product shape

**Decision**  
Build a seller-facing prioritization app, not a notebook and not a generic BI dashboard.

**Why**  
The core user question is operational: which open deal deserves attention now?

**Trade-off**  
Higher usability and stronger product judgment, with less raw modeling surface area than a notebook-heavy submission.

**User impact**  
The evaluator can open the app and understand value in under a minute.

## 2. Stack choice

**Decision**  
Keep Streamlit for V1.1.

**Why**  
It remains the fastest path to a polished, runnable submission with filters, queue, explainer, and manager summary.

**Trade-off**  
Less flexible than a React/FastAPI stack for long-term productization, but much safer for a challenge submission.

**User impact**  
The app starts locally with one command and a bundled dataset.

## 3. Dataset packaging

**Decision**  
Bundle the full public dataset in `./data` and keep CSV upload as an override.

**Why**  
The original no-CSV packaging created friction for demo and review. The dataset is small enough to ship.

**Trade-off**  
Slightly larger repo, but materially better reviewer experience.

**User impact**  
Zero manual data setup is required for the default run.

## 4. Modeling philosophy

**Decision**  
Use an explainable prioritization score instead of a supervised black-box model.

**Why**  
Trust matters. Sellers and hiring managers can inspect the logic directly.

**Trade-off**  
Lower theoretical performance ceiling than a tuned ML model with richer activity data.

**User impact**  
Every ranked deal includes a plain-language explanation and next action.

## 5. Grain and scoring target

**Decision**  
Use `sales_pipeline.csv` as the opportunity fact table and score only open deals.

**Why**  
One row equals one opportunity, and only `Prospecting` plus `Engaging` are actionable.

**Trade-off**  
Visible queue size is smaller, but the app stays aligned with real seller workflow.

**User impact**  
The queue is operational, not retrospective.

## 6. Signals included

**Decision**  
Score each open deal with five components:

- Historical win signal
- Stage momentum
- Account fit
- Freshness
- Rep focus capacity

**Why**  
These are explainable, commercially intuitive, and derivable from the provided schema.

**Trade-off**  
No activity recency, contact engagement, or multi-threading signals because the dataset does not contain them.

**User impact**  
The explanation feels like RevOps logic rather than arbitrary math.

## 7. Historical priors

**Decision**  
Use smoothed win rates by rep, manager, region, product, series, and sector.

**Why**  
Raw rates overfit on small samples.

**Trade-off**  
Slightly less intuitive than plain win rate, but much more stable.

**User impact**  
Thin slices do not dominate the queue with misleading extremes.

## 8. Aging behavior

**Decision**  
Penalize old deals relative to the median won cycle, with a moderate cap.

**Why**  
Pipeline drag matters, but staleness should not dominate the entire score.

**Trade-off**  
Some legitimately long-cycle deals may be underrated.

**User impact**  
Stale opportunities surface for action without collapsing the ranking into "sort by age."

## 9. Value framing

**Decision**  
Expose estimated revenue impact as a proxy, not as a certainty.

**Why**  
The interface benefits from business context, but open deals do not provide a reliable realized value.

**Trade-off**  
Proxy value is weaker than a true expected revenue model.

**User impact**  
The seller sees commercial context without the app pretending to predict booked revenue exactly.

## 10. UX structure

**Decision**  
Organize the experience into overview, priority queue, deal explainer, manager view, and methodology.

**Why**  
This mirrors the needs of seller, manager, and evaluator in a single demo flow.

**Trade-off**  
Fewer flashy visuals than a dashboard-centric approach.

**User impact**  
The demo flow is obvious and screenshot-friendly.

## 11. Robustness

**Decision**  
Harden file validation, schema checks, date parsing, numeric coercion, and tie ordering.

**Why**  
A challenge package should fail clearly, not ambiguously.

**Trade-off**  
More engineering effort than a quick demo, but far less reviewer friction.

**User impact**  
Errors point to the exact broken file or missing columns.

## 12. Testing

**Decision**  
Concentrate automated tests on data contract and ranking logic.

**Why**  
Those are the most failure-prone and most important parts of the product promise.

**Trade-off**  
UI rendering is still primarily verified manually.

**User impact**  
The queue logic is more credible and regression-resistant.

## 13. AI Master fit

This submission is intentionally stronger than a baseline copy-paste response because it combines:

- problem framing
- product judgment
- explainable logic
- runnable code
- packaging for reviewer experience
- explicit process evidence

## 14. If this became V2

- Compare rules baseline vs supervised model
- Add calibration and lift analysis
- Add CRM write-back or Slack delivery
- Add admin controls for weights and thresholds
- Add observability for adoption and recommendation usage

