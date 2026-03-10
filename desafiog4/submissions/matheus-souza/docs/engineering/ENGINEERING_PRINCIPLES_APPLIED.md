# Engineering Principles Applied To Real Code

This note exists to avoid weak claims like "I followed Clean Code." The goal is to show where classic engineering principles appear in the actual Python code shipped in this submission.

## Clean Code - Robert C. Martin

The important part is not naming the book. It is showing the code shape.

### Applied in this codebase

- Centralized business constants live in `solution/lead_scorer/constants.py`
  - `COMPONENT_WEIGHTS`
  - `STAGE_MOMENTUM`
  - `PRIORITY_BANDS`
- Data validation is isolated in `solution/lead_scorer/data.py`
- Feature engineering is isolated in `solution/lead_scorer/features.py`
- Final scoring and explanation generation are isolated in `solution/lead_scorer/scoring.py`

### Why it matters

If a reviewer sees `COMPONENT_WEIGHTS["historical_win_signal"]` instead of scoring numbers scattered through UI and data-loading code, they can tell the business logic is maintained as knowledge, not as copy-paste.

This is the practical equivalent of the "SCORE_CONFIG" principle in a Python codebase.

## Clean Architecture - Robert C. Martin

This project is not a textbook Clean Architecture implementation, and it should not claim to be one. But the dependency direction is still intentional:

- `app.py` handles Streamlit UI concerns
- `lead_scorer/data.py` handles dataset access and schema validation
- `lead_scorer/features.py` transforms raw data into domain-relevant signals
- `lead_scorer/scoring.py` turns those signals into a ranked decision output

### Why it matters

The business scoring logic does not depend on Streamlit widgets. That means a future frontend change does not require rewriting the scoring core.

For a time-boxed challenge, this is the correct level of architecture: enough separation to preserve options, without pretending the project needed service boundaries or framework-heavy ceremony.

## Domain-Driven Design - Eric Evans

The code tries to speak the language of RevOps instead of generic programming placeholders.

### Applied in this codebase

- `priority_score`
- `priority_band`
- `estimated_revenue_impact`
- `historical_win_signal`
- `stage_momentum`
- `account_fit`
- `focus_capacity`
- `why_now`
- `next_action`

### Why it matters

A reviewer can read the code and understand what the product is trying to optimize. Names like `historical_win_signal` are more maintainable than vague alternatives like `score_a` or `metric_2`.

## A Philosophy of Software Design - John Ousterhout

Complexity is anything that makes the system harder to change than it should be.

### Applied in this codebase

- Schema validation is concentrated in `data.py`
- Historical priors and feature generation are concentrated in `features.py`
- Ranking and natural-language explanations are concentrated in `scoring.py`
- Test discovery is now isolated with `pytest.ini`, avoiding cross-folder collection noise

### Why it matters

Changing a data-contract rule is localized. Changing a score threshold is localized. Changing the UI copy is localized. That is the right kind of simplicity for an MVP.

## The Pragmatic Programmer - Hunt and Thomas

The most important DRY principle here is: each piece of knowledge should live in one place.

### Applied in this codebase

- Expected CSV schemas live in `EXPECTED_FILES`
- Priority thresholds live in `PRIORITY_BANDS`
- Score weights live in `COMPONENT_WEIGHTS`
- Stage defaults live in `STAGE_MOMENTUM`

### Why it matters

When a rule changes, the reviewer should know exactly where to go. That is easier to trust than duplicated literals spread across multiple files.

## Designing Data-Intensive Applications - Martin Kleppmann

The architecture should follow the data, not the other way around.

### Applied in this codebase

The implementation starts from the real CSV grain:

1. `sales_pipeline.csv` is treated as the opportunity fact table
2. `accounts.csv`, `products.csv`, and `sales_teams.csv` enrich that fact table
3. Historical win behavior is derived from `Won` and `Lost` rows only
4. Only open deals (`Prospecting` and `Engaging`) are prioritized operationally

### Why it matters

The app structure follows the data model and the business action model, instead of forcing the challenge into an unnecessary ML or microservices story.

## Refactoring - Martin Fowler

Readable code is a delivery artifact, not a style preference.

### Applied in this codebase

- The code favors named helper functions over large inline expressions
- Tests document expected behavior of scoring and validation
- `why_now` and `next_action` are explicit outputs, not hidden score consequences

### Why it matters

A developer opening the project later can understand the ranking logic faster because the code is organized around intent, not just execution.

## Building Microservices - Sam Newman

The senior decision here was not "use microservices." It was "do not use them yet."

### Applied in this submission

The project is a modular local application:

- one deployable unit
- one data-loading path
- one scoring engine
- one UI

That is not a limitation for this MVP. It is the right trade-off.

See `docs/architecture/adr/ADR-001-monolith-vs-microservices.md` for the explicit decision record.

## Final point

Any candidate can write "followed Clean Code." What matters is whether a reviewer can open the repository and see:

- where the business rules live
- where the data contract lives
- where the UI stops and the scoring starts
- where architectural trade-offs were made consciously

That is what these files are meant to prove.
