# ADR-001: Monolith First, With Clear Module Boundaries

## Status

Accepted

## Context

This challenge asks for a working decision tool, not a distributed platform. The current scope is:

- one local operator-facing application
- static CSV data
- no authentication
- no multi-tenant persistence
- no webhook/event-driven integration requirements

The risk in this environment is not under-distribution. It is over-engineering.

## Decision

Keep the submission as a modular monolith:

- Streamlit UI in `app.py`
- business constants in `lead_scorer/constants.py`
- data access and schema validation in `lead_scorer/data.py`
- feature engineering in `lead_scorer/features.py`
- ranking and explanations in `lead_scorer/scoring.py`

## Rationale

This keeps the delivery unit simple while preserving future extraction paths.

The important architectural move is not service decomposition. It is boundary clarity.

For this MVP:

- one process is enough
- one scoring engine is enough
- one UI is enough
- deployment simplicity matters more than distributed scalability

## Consequences

### Positive

- reviewer can run the app quickly
- debugging path is linear
- scoring logic remains testable outside the UI
- future migration to another UI is possible without rewriting the scoring core

### Negative

- scaling beyond a local demo would require new boundaries for persistence, auth, and integrations
- background recomputation and external CRM sync would likely justify service extraction later

## Migration path if this became a product

1. Keep the modular monolith
2. Add persistent storage and auth
3. Extract scoring into a dedicated service only when recalculation or concurrency justifies it
4. Add integration services for CRM sync or coaching APIs when those become real product requirements

## Why this matters in the submission

This ADR exists to show that microservices were not ignored out of inexperience. They were rejected deliberately because they would add operational complexity without improving the challenge outcome.
