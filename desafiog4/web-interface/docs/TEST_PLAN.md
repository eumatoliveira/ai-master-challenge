# Test Plan

## Current State

Verified now:

- `npm run build`

Not yet implemented:

- automated unit tests
- integration tests
- e2e tests
- SRE failure simulation

## Unit Tests

Target files:

- [`src/application/lead-scorer.ts`](../src/application/lead-scorer.ts)
- [`src/infrastructure/csv.ts`](../src/infrastructure/csv.ts)
- [`src/presentation/render.ts`](../src/presentation/render.ts)

Scenarios:

1. Computes deterministic priority ordering from a fixed CSV fixture.
2. Preserves explanation fields for every scored deal.
3. Rejects malformed CSV rows or missing headers in [`src/infrastructure/csv.ts`](../src/infrastructure/csv.ts).
4. Throws when `#app` is missing in [`src/main.ts`](../src/main.ts).
5. Skips parallax updates when `prefers-reduced-motion` is enabled.
6. Preserves section IDs required by navigation.

## Integration Tests

Scenarios:

1. `index.html` + `src/main.ts` mount successfully.
2. Sidebar anchors navigate to existing sections.
3. CSV files in [`public/data`](../public/data) load and render the queue.
4. CSS classes referenced in markup exist in [`src/styles.css`](../src/styles.css).

## E2E Tests

Tool suggestion:

- Playwright

Scenarios:

1. User opens the app and sees the hero section.
2. User clicks "Priority Queue" in sidebar and scrolls to `#queue`.
3. User sees deal explainer gauge and breakdown.
4. Layout remains usable on mobile viewport.
5. Error state renders cleanly if the CSV fetch fails.

## SRE / Reliability Tests

Even though this version is static, reliability checks still matter.

Scenarios:

1. Simulate missing root element and verify fail-fast behavior.
2. Simulate reduced-motion preference and verify motion is disabled.
3. Simulate incomplete data arrays and verify rendering does not silently corrupt layout.
4. Simulate slow script load in browser devtools and verify first paint remains readable.

## Suggested Tooling

1. Vitest
2. Testing Library DOM
3. Playwright
4. Lighthouse CI
