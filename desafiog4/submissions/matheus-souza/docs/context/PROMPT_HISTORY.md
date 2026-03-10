# Prompt History and Architecture Notes

## Why this file exists

This document records the prompt thinking behind the submission, what was imagined architecturally, and what was actually implemented. It is meant to show judgment, not only the final artifact.

## Prompt history

### Prompt V1 - Product framing

**Goal imagined**
Turn the challenge into a real seller-facing decision tool instead of a notebook or generic BI dashboard.

**What this changed**
- Chose an operational queue over a research notebook
- Optimized for "what should I do now?" instead of "what model is smartest?"

### Prompt V2 - Explainable scoring

**Prompt idea**
"Design a lead/deal prioritization logic that a non-technical seller can trust and challenge."

**What this changed**
- Avoided black-box ML in V1
- Forced every high score to come with breakdown, `why_now`, and `next_action`

### Prompt V3 - Submission packaging

**Prompt idea**
"Package the work so a hiring manager can run it quickly and understand the trade-offs without reading 40 pages."

**What this changed**
- Bundled the Kaggle dataset in `solution/data`
- Added `PROCESS.md`, assumptions, decisions, tests, and generated CSV artifacts

### Prompt V4 - Staff Engineer framing

**Prompt idea**
"Document not only the product shape, but the engineering judgment: why rules live where they do, why the project stays modular, and why microservices were rejected for this MVP."

**What this changed**
- Added a concrete mapping from software-engineering books to the actual Python code
- Added an ADR for monolith-vs-microservices instead of leaving architecture implicit
- Strengthened the submission narrative from "working app" to "maintainable engineering decision"

## Architecture imagined vs implemented

### Imagined alternatives

1. **React + Tailwind + browser-side CSV parsing**
   - Stronger visual polish
   - Higher build risk and larger surface area for a time-boxed challenge

2. **React + FastAPI + supervised model**
   - Better long-term product story
   - Too much complexity for a first-pass submission baseline

3. **Notebook + charts**
   - Fastest to produce
   - Wrong product shape for the explicit challenge request

### Implemented choice

**Streamlit + pandas + explainable heuristic scoring**

Why:
- fastest path to working software
- easy local execution
- easy to keep business logic testable
- enough UI surface for seller, manager, and reviewer workflows

## Master prompt reference

Below is the architecture prompt provided as guidance for a more ambitious Staff Engineer / V2 direction. It was not implemented literally, but it informed what "beyond baseline" means for product judgment, maintainability, and architecture clarity.

```text
Pipeline Intelligence master prompt:
- Build a complete web app a seller can use without training
- Analyze the CSVs before coding
- Score deals on multiple explainable dimensions
- Provide AI coaching on demand
- Add manager views, weekly sprint, alerts, similar deals, and export options
- Document the scoring logic and process honestly
```

## What the Staff Engineer prompt added conceptually

The extended prompt matters because it pushes the solution past feature completeness and into engineering maturity:

- explicit separation of business rules from UI concerns
- named business concepts instead of generic variable names
- centralized rule knowledge instead of magic numbers
- architecture decisions documented as consequences, not taste
- a future-facing structure that still respects MVP constraints

In this submission, those ideas were adapted to the shipped Python package instead of copied literally from a JS/React architecture sketch.

## What was intentionally not implemented

- Anthropic API coaching in V1
  - Reason: the challenge does not require external API dependence, and a local-first package is safer for review.

- React single-file frontend
  - Reason: the gain in polish did not justify the higher integration risk inside the time budget.

- PDF export and animated trend widgets
  - Reason: useful enhancements, but secondary to a stable scoring baseline and reviewer-friendly setup.

## Next prompt if this became V2

```text
Keep the existing scoring baseline, then layer in:
1. similar-deal retrieval
2. weekly impact sprint view
3. optional Claude coaching with cached prompts per opportunity
4. export/report actions for manager pipeline review
```
