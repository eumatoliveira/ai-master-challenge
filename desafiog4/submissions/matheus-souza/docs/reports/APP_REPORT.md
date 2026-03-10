# App Report - Lead Scorer

## 1. Executive Summary

Lead Scorer is a local-first Streamlit application built to turn a CRM-style CSV snapshot into an actionable queue of open deals. The app answers a narrow operational question:

> Which open deal should a seller work now, and why?

The implementation favors explainability and reviewer speed over model sophistication. It is designed to be runnable locally, auditable by a hiring manager, and maintainable by another engineer opening the repository later.

## 2. Product Goal

The app is not a notebook and not a generic BI dashboard.

Its product goal is:

- reduce seller decision paralysis on Monday-morning pipeline review
- prioritize only active deals (`Prospecting` and `Engaging`)
- explain the score in plain operational language
- expose both seller-level and manager-level views

## 3. Runtime and Stack

- Language: Python
- UI framework: Streamlit
- Data processing: pandas
- Test framework: pytest
- Runtime mode: local execution

Pinned dependencies in [`solution/requirements.txt`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/requirements.txt):

- `streamlit==1.45.1`
- `pandas==2.2.3`
- `pytest==8.3.5`

## 4. Source Structure

App entry point:

- [`solution/app.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/app.py)

Business logic:

- [`solution/lead_scorer/constants.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/constants.py)
- [`solution/lead_scorer/data.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/data.py)
- [`solution/lead_scorer/features.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/features.py)
- [`solution/lead_scorer/scoring.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/scoring.py)

UI modules:

- [`solution/ui/styles.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/styles.py)
- [`solution/ui/hero.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/hero.py)
- [`solution/ui/filters.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/filters.py)
- [`solution/ui/queue.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/queue.py)
- [`solution/ui/explainer.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/explainer.py)
- [`solution/ui/manager.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/manager.py)
- [`solution/ui/methodology.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/ui/methodology.py)

Tests:

- [`solution/tests/test_data.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/tests/test_data.py)
- [`solution/tests/test_scoring.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/tests/test_scoring.py)

## 5. Data Inputs

Bundled CSVs:

- `accounts.csv`
- `products.csv`
- `sales_teams.csv`
- `sales_pipeline.csv`

The app supports two data-source paths:

1. bundled dataset from `./data`
2. uploaded CSVs from the sidebar

Both paths converge through the same validation logic in [`data.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/data.py).

## 6. Data Pipeline

The data flow is:

1. load CSV files
2. normalize column names
3. validate required schemas
4. coerce date and numeric fields
5. join pipeline + accounts + products + sales teams
6. derive historical priors from closed deals
7. derive open-deal features
8. score open deals
9. render filtered views in Streamlit

This pipeline is intentionally simple and inspectable.

## 7. Validation Rules

Schema and coercion rules live in [`data.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/data.py).

Current validation behavior:

- fail if any required CSV is missing
- fail if required columns are missing
- parse `engage_date` and `close_date` with coercion
- parse `close_value`, `sales_price`, `revenue`, and `employees` with coercion
- preserve warnings for incomplete or invalid dates

This design ensures the UI receives a validated `DatasetBundle`, not raw uncontrolled inputs.

## 8. Feature Engineering

Feature engineering lives in [`features.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/features.py).

Signals derived for open deals:

- `historical_win_signal`
- `stage_momentum`
- `account_fit`
- `freshness_score`
- `focus_capacity`
- `estimated_revenue_impact`

Context derived alongside the dataset:

- `reference_date`
- `global_win_rate`
- `median_won_cycle_days`
- `historical_deals`
- warnings

## 9. Scoring Logic

Scoring lives in [`scoring.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/scoring.py).

The final `priority_score` is an additive weighted blend of the five interpretable components defined in [`constants.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/constants.py).

Outputs attached to each open deal:

- `priority_score`
- `priority_band`
- `why_now`
- `next_action`
- `score_breakdown`
- `queue_rank`

This is intentionally a rules baseline, not a supervised model.

## 10. UI Experience

The app is organized into five tabs:

- Overview
- Priority Queue
- Deal Explainer
- Manager View
- Methodology

The user journey is:

1. open app
2. review top of queue
3. inspect one deal
4. understand why it ranked highly
5. switch to manager aggregation if needed

The UI uses a shared filter layer so all tabs read from the same filtered deal frame.

## 11. Explainability

Explainability is a first-class product choice, not a reporting afterthought.

Every scored row exposes:

- plain-language rationale via `why_now`
- next-step suggestion via `next_action`
- per-component view via `score_breakdown`

This improves reviewer trust and seller usability compared with a single opaque score.

## 12. Error Handling

Error handling strategy:

- invalid uploads stop early with sidebar error
- invalid bundled dataset stops with direct UI error
- empty filtered views return safe empty-state messages
- empty open pipeline returns an empty scored frame safely

This prevents silent failure and reduces ambiguity during demo.

## 13. Testing Coverage

Automated tests currently cover:

- bundled dataset smoke load
- uploaded dataset schema validation
- missing-file validation
- only open deals are prioritized
- deterministic ordering on ties
- score bounds
- explanation-field presence
- missing `engage_date` stability
- empty open pipeline behavior

The tests validate the core promise of the product: correct loading and stable ranking.

## 14. Performance Notes

For the current dataset size, performance is adequate.

Why:

- pandas is used for joins and vectorized feature derivation
- expensive data loading and scoring are cached with `st.cache_data`
- the open-deal dataset is materially smaller than the full pipeline after filtering to actionable stages

Current non-critical performance trade-offs:

- `scoring.py` uses `apply(axis=1)` for explanations and breakdowns
- UI rendering still builds per-row label strings in the explainer

These are acceptable for the current volume, but would be review points at larger scale.

## 15. Security Notes

Security risk is low in the current local-first scope.

Observed posture:

- no secrets in code
- no dynamic code execution
- no SQL surface
- file uploads are constrained to CSV and validated against expected schema

Known caution:

- the UI uses `unsafe_allow_html=True` for controlled local markup. This is acceptable only while all rendered HTML remains application-owned.

## 16. Maintainability Assessment

Current maintainability is good for the scoring core and improved for the UI after splitting it into dedicated modules.

Strong points:

- constants centralized
- validation isolated
- feature engineering isolated
- scoring isolated
- UI no longer lives in one 400-line file

Primary remaining hotspot:

- [`features.py`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/lead_scorer/features.py) still concentrates multiple responsibilities inside `build_open_deals_dataset()`

## 17. Known Limitations

- no CRM write-back
- no supervised model calibration
- no role-based access control
- no event/activity data
- no deploy target packaged in this version
- no live coaching integration

These are known scope decisions, not accidental omissions.

## 18. Recommended Next Steps

1. Split `build_open_deals_dataset()` into smaller feature-generation helpers
2. Add regression tests for UI-adjacent formatting helpers where appropriate
3. Compare the heuristic baseline against a simple supervised benchmark
4. Add export/share actions for manager review
5. Refresh screenshots after the latest UI refactor

## 19. Verification Status

Technical validation run:

- `python -m py_compile ...` -> passed
- `python -m pytest -q submissions/matheus-souza/solution/tests` -> `9 passed`

This report is based on the code and structure currently present in the repository, not on an imagined V2 architecture.
