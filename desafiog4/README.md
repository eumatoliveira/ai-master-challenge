# Pipeline Intelligence

## PT-BR executive summary

Submissao de challenge focada em parecer uma ferramenta real de priorizacao comercial, nao um notebook ou dashboard escolar. A aplicacao roda localmente com **Streamlit**, traz o dataset publico empacotado em `./data`, aceita upload dos mesmos 4 CSVs como override e entrega uma fila explicavel de deals abertos com score, prioridade, impacto estimado e proxima acao.

O objetivo operacional e simples: responder em segundos **"qual deal atacar agora e por que?"** para vendedor, manager e RevOps. Esta versao reforca demo imediata, processo narrado, red-teaming do scoring e um fluxo mais forte para avaliacao de hiring manager.

## AI Master challenge fit

This package is designed to match the intent of the G4 AI Master process:

- It starts from the business problem, not from the model.
- It uses AI-adjacent tooling to ship a working solution, not a deck.
- It keeps the logic explainable enough for a human operator to trust.
- It includes process evidence and decision trade-offs instead of only the final artifact.

## Overview

Pipeline Intelligence is a local-first, explainable prioritization app for CRM pipeline review. It is built for a seller's Monday-morning workflow: open the queue, understand the score, and decide which deal deserves action right now.

This submission intentionally optimizes for a usable decision tool under challenge time constraints:

- Product form: Streamlit app instead of notebook output
- Modeling philosophy: explainable score instead of opaque ML
- Operational scope: only open deals (`Prospecting` and `Engaging`)
- Runtime: bundled dataset in `./data`, with manual CSV upload as a fallback

## What the app shows

- Ranked queue of open deals
- `priority_score` and `priority_band`
- `estimated_revenue_impact`
- `why_now` and `next_action`
- Component-level score breakdown
- Manager summary view by manager and regional office
- Monday-morning narrative and seller simulation

## Dataset

Bundled dataset source:

- Kaggle: https://www.kaggle.com/datasets/agungpambudi/crm-sales-predictive-analytics
- License: CC0 1.0 Public Domain
- Included files:
  - `data/accounts.csv`
  - `data/products.csv`
  - `data/sales_teams.csv`
  - `data/sales_pipeline.csv`

The bundled dataset observed in this package contains:

- `8,800` opportunities
- `2,089` open opportunities
- `85` accounts
- `7` products
- `35` sales-team rows

## Quickstart

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The default path is zero-config: the app auto-loads the bundled dataset from `./data`.

To override the demo data, upload the four challenge CSVs from the Streamlit sidebar.

## 60-second walkthrough

1. Open the app and confirm the status message: `Ready to run with bundled kaggle demo dataset.`
2. Read the Monday brief on the `Overview` tab.
3. Click the seller simulation button to create a fast demo moment.
4. Open `Priority Queue` to inspect the full ranked list.
5. Open `Deal Explainer` to inspect one opportunity and the score breakdown.
6. Open `Manager View` to see where coaching or load balancing is needed.

## Process evidence

Submission evidence in this package:

- [docs/DECISIONS_AND_TRADEOFFS.md](/c:/Users/mathe/desafiog4/docs/DECISIONS_AND_TRADEOFFS.md)
- [docs/PROCESS_LOG.md](/c:/Users/mathe/desafiog4/docs/PROCESS_LOG.md)
- [docs/PROCESS_LOG_TEMPLATE.md](/c:/Users/mathe/desafiog4/docs/PROCESS_LOG_TEMPLATE.md)

## 5 Non-Obvious Insights From The Data

These are real findings from the bundled dataset, not generic CRM assumptions:

### 1. The open pipeline is dramatically older than historical winners

Historical won deals close in a median of `57` days from engagement. In the open snapshot, `1,479` of `2,089` open deals (`70.8%`) are already older than `90` days. This is the strongest reason the scorer includes a freshness penalty and a Monday warning state.

### 2. The "large deal paradox" does not hold here

The dataset does **not** show that larger deals systematically win less. In fact, the strongest closed-deal bucket in this snapshot is the mid-range `5k-20k`, with perfect observed conversion in `641` closed rows. That number is suspiciously clean, so the right reaction is not to overfit to size, but to keep value as context and momentum as the primary decision driver.

### 3. Product mix matters more than a generic "push the flagship" rule

`MG Special` posts the best win rate among products with meaningful volume: `64.8%` across `1,223` closed deals. `MG Advanced` is materially worse at `60.3%` across `1,084` deals. That gap is large enough to influence prioritization, but not large enough to replace rep-level and stage-level context.

### 4. Manager spread exists, but it is not dominant

The difference between the best and worst manager win rate in the snapshot is only `2.35` percentage points (`64.4%` vs `62.1%`). That means manager signal should inform the score, but not overpower direct deal conditions.

### 5. The pipeline is overloaded relative to human attention

The open snapshot contains `2,089` deals spread across only `27` active sellers, or `77.4` open deals per seller on average. The product problem is not "find one perfect model"; it is "help a human cut through too much noise every Monday."

## Red Team: Where This Scoring Can Fail

### Hypothesis 1: It may over-reward momentum

The score rewards stage progress and freshness. A strategic enterprise deal slowed down by customer procurement could be underrated. In a real product, this would justify a manual strategic-deal override.

### Hypothesis 2: Rep history can still disadvantage thin-history sellers

The model smooths historical priors, but a new rep or recently moved rep can still inherit too little positive signal. A V2 should gate rep-level win priors by minimum sample size and fall back more aggressively to team baselines.

### Hypothesis 3: The dataset snapshot may exaggerate aging pressure

Because so many open deals are already very old, the freshness signal is directionally useful but should not be mistaken for production-grade CRM truth. This is a challenge dataset, not a live pipeline system with activity logs.

## ROI Framing

Using only numbers observable in the bundled dataset:

- Closed-deal historical win rate: `63.2%`
- Average won deal value: `$2,361`
- Active open deals in the current snapshot: `2,089`

If prioritization improved conversion by only `5` percentage points on the current open snapshot, that would mean roughly `104` additional wins. At the historical average won deal value, that implies about **`$246.6k` of additional captured value** on a snapshot basis.

This is intentionally conservative in structure and explicit in limitation: it is not a quarterly forecast, because the dataset does not give enough operating context to claim one honestly.

## Demo Moment

The app now includes a simple seller simulation:

- Pick a seller from the active filter set
- Click `Simulate seller Monday`
- The UI reframes the queue as a Monday brief with the top 3 recommended actions

This exists for one reason: help a reviewer understand the product in under 10 seconds without reading the methodology first.

## Screenshots

Stored in [`assets/screenshots`](/c:/Users/mathe/desafiog4/assets/screenshots):

- [overview.png](/c:/Users/mathe/desafiog4/assets/screenshots/overview.png)
- [priority-queue.png](/c:/Users/mathe/desafiog4/assets/screenshots/priority-queue.png)
- [deal-explainer.png](/c:/Users/mathe/desafiog4/assets/screenshots/deal-explainer.png)
- [manager-view.png](/c:/Users/mathe/desafiog4/assets/screenshots/manager-view.png)

## Scoring summary

The score is a weighted blend of five interpretable components:

- Historical win signal: smoothed priors by rep, manager, region, product, series and sector
- Stage momentum: `Engaging` gets a higher signal than `Prospecting`
- Account fit: larger and more established accounts score higher
- Freshness: aging deals lose points relative to the median won cycle
- Rep focus capacity: reps with fewer open deals receive a small bonus

This version does **not** attempt supervised ML calibration. The goal is trust and speed, not maximum model complexity.

## Project map

- Python app:
  - [app.py](/c:/Users/mathe/desafiog4/app.py)
  - [lead_scorer](/c:/Users/mathe/desafiog4/lead_scorer)
  - [tests](/c:/Users/mathe/desafiog4/tests)
- Root docs:
  - [docs/README.md](/c:/Users/mathe/desafiog4/docs/README.md)
  - [docs/WORKSPACE_MAP.md](/c:/Users/mathe/desafiog4/docs/WORKSPACE_MAP.md)
- Submission package:
  - [submissions/matheus-souza](/c:/Users/mathe/desafiog4/submissions/matheus-souza)
- TypeScript web interface:
  - [web-interface/README.md](/c:/Users/mathe/desafiog4/web-interface/README.md)
- AI tooling workspace:
  - [devaios-clean-ai](/c:/Users/mathe/desafiog4/devaios-clean-ai)

## Validation and error handling

The app validates:

- presence of the 4 expected CSVs
- required columns for each file
- date parsing for `engage_date` and `close_date`
- numeric coercion for `close_value`, `sales_price`, `revenue`, and `employees`

If the bundled dataset is incomplete or an uploaded file does not match the schema, the app fails with a direct, file-specific error.

## Tests

```bash
python -m pytest -q
```

Current automated coverage focuses on the critical logic:

- bundled dataset smoke load
- missing file and missing column validation
- only open deals are prioritized
- deterministic ordering on ties
- explanation fields are always present
- stability when `engage_date` is missing
- empty-open-pipeline edge case

## Limitations

- No CRM write-back
- No supervised model or calibration analysis
- No role-based access control
- No production logging or observability stack
- Screenshots are static artifacts; video demo is not included
- The dataset snapshot is unusually stale and lacks activity-event granularity

## Next steps

- Compare the rules baseline against logistic regression or gradient boosting
- Add admin controls for score weights and thresholds
- Push recommendations into CRM or Slack
- Track adoption and lift after seller actions
