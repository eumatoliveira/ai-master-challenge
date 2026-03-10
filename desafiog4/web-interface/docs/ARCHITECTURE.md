# Architecture Map

## Purpose

This project is a single-page TypeScript interface that consolidates five stitch prototypes into one navigable app and drives the UI with real CSV data plus a TypeScript port of the Lead Scorer heuristic.

## File Map

- [`index.html`](../index.html)
  - Entry point
  - Hosts the `#app` root
- [`src/main.ts`](../src/main.ts)
  - Bootstrap flow
  - Loading and error states
  - Parallax behavior
- [`src/application/lead-scorer.ts`](../src/application/lead-scorer.ts)
  - Core prioritization logic
  - Dashboard model assembly
- [`src/domain/types.ts`](../src/domain/types.ts)
  - Contracts between layers
- [`src/infrastructure/csv.ts`](../src/infrastructure/csv.ts)
  - CSV loading and normalization
- [`src/presentation/render.ts`](../src/presentation/render.ts)
  - HTML rendering for sections and cards
- [`src/styles.css`](../src/styles.css)
  - Design system
  - Layout
  - Animation and responsive rules
- [`README.md`](../README.md)
  - Operational guide
  - Navigation links
- [`docs/TEST_PLAN.md`](./TEST_PLAN.md)
  - Suggested test strategy

## Section Map

- `#overview`
  - Hero and KPI summary
- `#queue`
  - Priority queue table and alert card
- `#explainer`
  - Deal score breakdown and coaching card
- `#manager`
  - Manager visibility cards
- `#methodology`
  - Scoring dimensions

## Change Impact Guide

- Change section IDs:
  - impacts sidebar anchors and section navigation in [`src/presentation/render.ts`](../src/presentation/render.ts)
- Change CSS class names:
  - impacts rendered markup in [`src/presentation/render.ts`](../src/presentation/render.ts)
- Change the app root in [`index.html`](../index.html):
  - impacts bootstrap in [`src/main.ts`](../src/main.ts)
- Change parallax behavior:
  - impacts user motion experience and accessibility
- Change CSV schema assumptions:
  - impacts [`src/infrastructure/csv.ts`](../src/infrastructure/csv.ts)
  - may break scoring fields consumed by [`src/application/lead-scorer.ts`](../src/application/lead-scorer.ts)

## Suggested Future Split

If this app grows, split by responsibility:

1. `src/application/focus-queue.ts`
2. `src/application/manager-summary.ts`
3. `src/presentation/parallax.ts`
4. `src/presentation/sections/*.ts`

This keeps CAE-NM traceability without over-fragmenting the MVP.
