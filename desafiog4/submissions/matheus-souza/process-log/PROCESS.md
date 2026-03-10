# Process Log

## Snapshot

- Date: 2026-03-09
- Version: V1.1
- Goal: Ship a stronger Challenge 003 submission package without changing the core product direction.
- Reviewer target: Hiring manager first, RevOps second.

## Tools used

| Tool | Why I used it |
|---|---|
| Codex / GPT-5 | Explore the environment, implement the app, refine the scoring flow, and package the submission |
| Python + pandas | Read the real dataset, join tables, engineer signals, and export proof artifacts |
| Streamlit | Build a seller-facing interface that runs locally |
| pytest | Verify data contract and ranking behavior |

## Workflow

1. I started from the business problem: a seller needs to know what to work on now, not inspect a notebook.
2. I inspected the local environment and discovered the app package was not present in the workspace.
3. I located the public Kaggle dataset, confirmed the schema and row counts, and copied the four CSVs into the project.
4. I implemented the package from scratch: loaders, validation, feature engineering, scoring logic, explanations, and Streamlit UI.
5. I wrote automated tests for the critical business logic instead of spending the same effort on UI automation first.
6. I generated proof artifacts from the real dataset and reorganized the package into the submission format expected by the challenge repo.

## Where AI was useful

- Turning the vague brief into a concrete product shape
- Generating the initial code skeleton quickly
- Producing tests and docs in parallel with implementation
- Speeding up iteration after each validation step

## Where AI was wrong and how I corrected it

- AI initially assumed the application package already existed locally. I verified the filesystem and switched to reconstructing the solution from scratch.
- A large first patch exceeded environment limits. I split the implementation into smaller, safer file edits.
- A refactor to remove pandas warnings introduced datetime dtype regressions. I reran `pytest`, isolated the failure, and changed the conversions to `assign`.

## What I added that AI alone would not

- The decision to optimize for a usable RevOps tool instead of maximizing modeling complexity
- The choice to bundle the dataset for zero-friction demo while keeping upload override
- The reviewer-oriented packaging: submission README, assumptions, decisions, results artifacts, and narrative process log
- The insistence on deterministic ranking and file-specific validation errors

## Validation

- Command: `python -m pytest`
- Result: `9 passed`
- Coverage emphasis: bundled-data smoke load, schema validation, open-deal filtering, deterministic ordering, explanation presence, missing-date stability
- Command: `python -m streamlit run app.py --server.headless true`
- Result: local smoke test responded with HTTP `200`
- Coverage emphasis: import path, bundled dataset path, and app bootstrap

## Evidence included

- Narrative log: this file
- Decision log: [`../docs/engineering/DECISIONS_AND_TRADEOFFS.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/engineering/DECISIONS_AND_TRADEOFFS.md)
- Assumptions: [`../docs/engineering/ASSUMPTIONS.md`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/docs/engineering/ASSUMPTIONS.md)
- Generated artifacts: [`../solution/results`](/c:/Users/mathe/desafiog4/submissions/matheus-souza/solution/results)

## Next improvement if I had one more hour

- Capture polished live-app screenshots and add them to the submission README.
