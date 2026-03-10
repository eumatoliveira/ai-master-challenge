# Assumptions

## Business assumptions

- The most important user is the seller opening the pipeline at the start of the week.
- The score should optimize rep focus, not maximize theoretical predictive complexity.
- Time wasted on weak deals is more expensive than failing to over-prioritize every marginal opportunity.

## Data assumptions

- `sales_pipeline.csv` is the correct fact table because each row is one opportunity.
- Open-deal prioritization should only consider `Prospecting` and `Engaging`.
- `Won` and `Lost` deals are historical evidence, not targets for direct action.
- `engage_date` may be missing for `Prospecting` and that should not break the score.
- Product price is a reasonable proxy input for estimated impact when open-deal value is not reliable.

## Scoring assumptions

- Smoothed win priors are safer than raw conversion rates for small slices.
- `Engaging` should receive a higher momentum signal than `Prospecting`.
- Account size and maturity are useful proxies for fit in the absence of richer buyer data.
- Aging matters, but should be a moderate penalty rather than the dominant signal.
- Capacity matters: reps with fewer open deals can act faster on a high-potential opportunity.

## What remains unknown

- Actual seller adoption constraints in the live organization
- Whether RevOps would prefer different weights by segment, region or manager
- What lift this heuristic would achieve against current prioritization behavior
- Which production integration target would matter first: CRM, Slack, email or dashboard embed

