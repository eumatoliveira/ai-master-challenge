/**
 * Shared scoring constants ported from the Python Lead Scorer baseline.
 * Keep these values aligned with the heuristic model or the UI will drift
 * away from the ranked outputs used elsewhere in the project.
 */
export const OPEN_STAGES = new Set(["Prospecting", "Engaging"]);
export const CLOSED_STAGES = new Set(["Won", "Lost"]);

export const COMPONENT_WEIGHTS = {
  historicalWinSignal: 0.3,
  stageMomentum: 0.23,
  accountFit: 0.2,
  freshnessScore: 0.15,
  focusCapacity: 0.12
} as const;

export const COMPONENT_LABELS = {
  historicalWinSignal: "Historical win signal",
  stageMomentum: "Stage momentum",
  accountFit: "Account fit",
  freshnessScore: "Freshness",
  focusCapacity: "Rep focus capacity"
} as const;

export const STAGE_MOMENTUM: Record<string, number> = {
  Prospecting: 0.48,
  Engaging: 0.82
};

export const PRIORITY_BANDS = [
  { threshold: 75, label: "Act Now" },
  { threshold: 60, label: "Focus This Week" },
  { threshold: 0, label: "Nurture" }
] as const;
