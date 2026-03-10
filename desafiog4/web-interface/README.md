# Pipeline Intelligence Web Interface

TypeScript front-end rebuilt from five visual prototypes and aligned to the real Lead Scorer logic.

## Structure

- app entry:
  - [`index.html`](./index.html)
  - [`src/main.ts`](./src/main.ts)
- domain and scoring:
  - [`src/domain`](./src/domain)
  - [`src/application`](./src/application)
- data loading:
  - [`src/infrastructure`](./src/infrastructure)
- rendering and formatting:
  - [`src/presentation`](./src/presentation)
- bundled CSV seed data:
  - [`public/data`](./public/data)
- visual references:
  - [`assets/prototypes`](./assets/prototypes)
- technical docs:
  - [`docs/README.md`](./docs/README.md)

## App Map

- [`index.html`](./index.html)
- [`src/main.ts`](./src/main.ts)
- [`src/styles.css`](./src/styles.css)
- [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md)
- [`docs/TEST_PLAN.md`](./docs/TEST_PLAN.md)

## What This App Is

Single-page "war room" interface for pipeline prioritization, with:

- Monday overview
- priority queue
- deal explainer
- manager view
- scoring methodology

## Where To Change Things

- Bootstrap, loading flow and parallax:
  - [`src/main.ts`](./src/main.ts)
- Scoring model and queue generation:
  - [`src/application/lead-scorer.ts`](./src/application/lead-scorer.ts)
- CSV parsing and schema assumptions:
  - [`src/infrastructure/csv.ts`](./src/infrastructure/csv.ts)
- Visual system and responsive behavior:
  - [`src/styles.css`](./src/styles.css)
- Section rendering:
  - [`src/presentation/render.ts`](./src/presentation/render.ts)

## What Can Break

- Changing `#app` breaks bootstrap in [`src/main.ts`](./src/main.ts)
- Changing section IDs breaks sidebar anchors
- Changing class names without CSS updates breaks layout
- Changing parallax logic can hurt accessibility and scroll performance

## Stack

- Vite
- TypeScript
- CSS
- browser fetch API for local CSV loading

## Run with npm

```bash
npm install
npm run dev
```

## Run with pnpm

```bash
pnpm install
pnpm dev
```

## Validation

```bash
npm run build
```

## Testing Guide

- Build validation:
  - [`docs/TEST_PLAN.md`](./docs/TEST_PLAN.md)
- Architecture and impact map:
  - [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md)

## Clean Code / Refactoring Suggestions

1. Extract static data into `src/data.ts`.
2. Split render helpers into `renderOverview`, `renderQueue`, `renderManager`.
3. Move parallax logic into `src/parallax.ts`.
4. Add DOM-level unit tests with Vitest.
5. Add Playwright e2e coverage for section navigation.
6. Add reduced-motion regression test.
7. Replace giant template string with smaller renderer functions.
8. Introduce runtime validation for data arrays.
9. Add Lighthouse CI for performance and accessibility checks.
10. Add feature flags for experimental sections.

## Reliability / SRE Suggestions

1. Test missing root element fail-fast path.
2. Test incomplete metric payload fallback.
3. Test slow-device scroll performance under parallax.
4. Add visual fallback when JavaScript fails to execute.
5. Monitor render cost if dynamic data is introduced.
6. Add basic error boundary pattern if migrated to React.
7. Simulate empty queue state.
8. Simulate missing methodology cards.
9. Add performance budget on build output.
10. Track interaction errors in browser telemetry.

## Prototype Sources

- [`assets/prototypes/overview-dashboard`](./assets/prototypes/overview-dashboard)
- [`assets/prototypes/priority-queue`](./assets/prototypes/priority-queue)
- [`assets/prototypes/deal-explainer`](./assets/prototypes/deal-explainer)
- [`assets/prototypes/manager-view`](./assets/prototypes/manager-view)
- [`assets/prototypes/methodology`](./assets/prototypes/methodology)

## Note

`pnpm` is supported by the project structure, but it was not installed on the machine at implementation time, so local execution with `pnpm` remains not verified.
