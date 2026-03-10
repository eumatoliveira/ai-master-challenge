import {
  CLOSED_STAGES,
  COMPONENT_LABELS,
  COMPONENT_WEIGHTS,
  OPEN_STAGES,
  PRIORITY_BANDS,
  STAGE_MOMENTUM
} from "../domain/constants";
import type { DashboardModel, DatasetBundle, FeatureContext, ScoredDeal } from "../domain/types";

function safeRank(values: Array<number | null>, ascending = true): number[] {
  const present = values
    .map((value, index) => ({ value, index }))
    .filter((item): item is { value: number; index: number } => item.value !== null)
    .sort((left, right) => (ascending ? left.value - right.value : right.value - left.value));

  if (present.length === 0) {
    return values.map(() => 0.5);
  }

  const ranks = new Array(values.length).fill(0.5);
  present.forEach((item, position) => {
    ranks[item.index] = present.length === 1 ? 0.5 : (position + 1) / present.length;
  });

  const nonNullMedian = [...ranks].sort((left, right) => left - right)[Math.floor(ranks.length / 2)] ?? 0.5;
  return ranks.map((value, index) => (values[index] === null ? nonNullMedian : value));
}

function daysBetween(start: Date, end: Date): number {
  const dayMs = 24 * 60 * 60 * 1000;
  return Math.floor((end.getTime() - start.getTime()) / dayMs);
}

function smoothedRates<T extends Record<string, unknown>>(
  records: T[],
  key: keyof T,
  globalWinRate: number,
  strength = 8
): Map<string, number> {
  const grouped = new Map<string, { won: number; count: number }>();
  records.forEach((record) => {
    const mapKey = String(record[key] ?? "");
    const current = grouped.get(mapKey) ?? { won: 0, count: 0 };
    const won = record.dealStage === "Won" ? 1 : 0;
    grouped.set(mapKey, { won: current.won + won, count: current.count + 1 });
  });

  return new Map(
    Array.from(grouped.entries()).map(([groupKey, stats]) => [
      groupKey,
      (stats.won + globalWinRate * strength) / (stats.count + strength)
    ])
  );
}

function bandForScore(score: number): string {
  return PRIORITY_BANDS.find((band) => score >= band.threshold)?.label ?? "Nurture";
}

function whyNow(deal: ScoredDeal): string {
  const positives: string[] = [];
  if (deal.stageMomentum >= 0.8) positives.push("already in Engaging");
  if (deal.historicalWinSignal >= 0.6) positives.push("strong historical win profile");
  if (deal.accountFit >= 0.7) positives.push("good account fit");
  if (deal.freshnessScore <= 0.4) positives.push("aging deal needs attention");
  if (deal.focusCapacity >= 0.7) positives.push("rep has room to focus");

  if (positives.length === 0) {
    return "Balanced opportunity with enough signal to stay visible in the weekly queue.";
  }

  return `Priority now because it is ${positives.slice(0, 2).join(" and ")}.`;
}

function nextAction(deal: ScoredDeal): string {
  if (deal.dealStage === "Engaging" && deal.freshnessScore <= 0.45) {
    return "Schedule a follow-up this week and close the next qualification gap.";
  }
  if (deal.dealStage === "Engaging") {
    return "Advance the active conversation with a concrete next meeting or commercial step.";
  }
  if (deal.engageDateMissing) {
    return "Move this prospect into a first live interaction to validate urgency.";
  }
  return "Confirm stakeholder interest and create a dated next step before the deal goes stale.";
}

function componentBreakdown(deal: ScoredDeal): Record<string, number> {
  return Object.entries(COMPONENT_LABELS).reduce<Record<string, number>>((result, [key, label]) => {
    const score = deal[key as keyof typeof COMPONENT_LABELS] as unknown as number;
    result[label] = Math.round(score * 100);
    return result;
  }, {});
}

export function buildDashboardModel(bundle: DatasetBundle): DashboardModel {
  const accountMap = new Map(bundle.accounts.map((account) => [account.account, account]));
  const productMap = new Map(bundle.products.map((product) => [product.product, product]));
  const salesTeamMap = new Map(bundle.salesTeams.map((team) => [team.salesAgent, team]));

  const modelingFrame = bundle.salesPipeline.map((deal) => ({
    ...deal,
    ...accountMap.get(deal.account),
    ...productMap.get(deal.product),
    ...salesTeamMap.get(deal.salesAgent)
  }));

  const warnings: string[] = [];
  const allDates = modelingFrame
    .flatMap((deal) => [deal.engageDate, deal.closeDate])
    .filter((date): date is Date => Boolean(date));
  const sortedDates = allDates.sort((left, right) => left.getTime() - right.getTime());
  const referenceDate = sortedDates[sortedDates.length - 1] ?? new Date();

  const closedDeals = modelingFrame.filter((deal) => CLOSED_STAGES.has(deal.dealStage));
  const historicalDeals = closedDeals.length;
  const globalWinRate =
    historicalDeals === 0 ? 0.5 : closedDeals.filter((deal) => deal.dealStage === "Won").length / historicalDeals;

  const wonDeals = closedDeals.filter(
    (deal): deal is typeof deal & { engageDate: Date; closeDate: Date } =>
      deal.dealStage === "Won" && deal.engageDate !== null && deal.closeDate !== null
  );
  const wonCycleDays = wonDeals.map((deal) => daysBetween(deal.engageDate, deal.closeDate)).sort((left, right) => left - right);
  const medianWonCycleDays =
    wonCycleDays.length === 0 ? 45 : wonCycleDays[Math.floor(wonCycleDays.length / 2)] ?? 45;

  if (historicalDeals < 100) {
    warnings.push("Historical closed-deal sample is small; win priors fall back heavily to the global rate.");
  }

  const groupRates = {
    salesAgent: smoothedRates(closedDeals, "salesAgent", globalWinRate),
    manager: smoothedRates(closedDeals, "manager", globalWinRate),
    regionalOffice: smoothedRates(closedDeals, "regionalOffice", globalWinRate),
    product: smoothedRates(closedDeals, "product", globalWinRate),
    series: smoothedRates(closedDeals, "series", globalWinRate),
    sector: smoothedRates(closedDeals, "sector", globalWinRate)
  };

  const openDealsBase = modelingFrame.filter((deal) => OPEN_STAGES.has(deal.dealStage));
  const currentYear = referenceDate.getUTCFullYear();
  const companyAges = openDealsBase.map((deal) =>
    deal.yearEstablished == null ? null : Math.max(0, Math.min(100, currentYear - deal.yearEstablished))
  );
  const revenueRanks = safeRank(openDealsBase.map((deal) => deal.revenue ?? null));
  const employeeRanks = safeRank(openDealsBase.map((deal) => deal.employees ?? null));
  const ageRanks = safeRank(companyAges);

  const repCounts = new Map<string, number>();
  openDealsBase.forEach((deal) => {
    repCounts.set(deal.salesAgent, (repCounts.get(deal.salesAgent) ?? 0) + 1);
  });
  const repCountRanks = safeRank(openDealsBase.map((deal) => repCounts.get(deal.salesAgent) ?? 0), true);

  const scoredDeals: ScoredDeal[] = openDealsBase.map((deal, index) => {
    const salesAgentWinRate = groupRates.salesAgent.get(deal.salesAgent) ?? globalWinRate;
    const managerWinRate = groupRates.manager.get(deal.manager ?? "") ?? globalWinRate;
    const regionalOfficeWinRate = groupRates.regionalOffice.get(deal.regionalOffice ?? "") ?? globalWinRate;
    const productWinRate = groupRates.product.get(deal.product) ?? globalWinRate;
    const seriesWinRate = groupRates.series.get(deal.series ?? "") ?? globalWinRate;
    const sectorWinRate = groupRates.sector.get(deal.sector ?? "") ?? globalWinRate;

    const historicalWinSignal =
      salesAgentWinRate * 0.23 +
      managerWinRate * 0.17 +
      regionalOfficeWinRate * 0.12 +
      productWinRate * 0.2 +
      seriesWinRate * 0.1 +
      sectorWinRate * 0.18;

    const stageMomentum = STAGE_MOMENTUM[deal.dealStage] ?? 0.5;
    const accountFit = revenueRanks[index] * 0.45 + employeeRanks[index] * 0.35 + ageRanks[index] * 0.2;
    const engageDateMissing = deal.engageDate === null;
    const ageDays = deal.engageDate ? daysBetween(deal.engageDate, referenceDate) : null;
    const ageRatio = ageDays === null ? 0 : Math.max(0, ageDays / Math.max(medianWonCycleDays, 1));
    const freshnessScore = engageDateMissing ? 0.58 : Math.min(0.96, Math.max(0.18, 0.92 - ageRatio * 0.35));
    const focusCapacity = repCountRanks[index];
    const estimatedRevenueImpact = Math.round((deal.salesPrice ?? 0) * (0.85 + accountFit * 0.45));

    const priorityScore =
      (historicalWinSignal * COMPONENT_WEIGHTS.historicalWinSignal +
        stageMomentum * COMPONENT_WEIGHTS.stageMomentum +
        accountFit * COMPONENT_WEIGHTS.accountFit +
        freshnessScore * COMPONENT_WEIGHTS.freshnessScore +
        focusCapacity * COMPONENT_WEIGHTS.focusCapacity) *
      100;

    const scoredDeal: ScoredDeal = {
      ...deal,
      salesAgentWinRate,
      managerWinRate,
      regionalOfficeWinRate,
      productWinRate,
      seriesWinRate,
      sectorWinRate,
      historicalWinSignal,
      stageMomentum,
      accountFit,
      engageDateMissing,
      ageDays,
      freshnessScore,
      repOpenDeals: repCounts.get(deal.salesAgent) ?? 0,
      focusCapacity,
      estimatedRevenueImpact,
      priorityScore: Math.round(priorityScore * 10) / 10,
      priorityBand: bandForScore(priorityScore),
      whyNow: "",
      nextAction: "",
      queueRank: 0,
      scoreBreakdown: {}
    };

    scoredDeal.whyNow = whyNow(scoredDeal);
    scoredDeal.nextAction = nextAction(scoredDeal);
    scoredDeal.scoreBreakdown = componentBreakdown(scoredDeal);
    return scoredDeal;
  });

  scoredDeals.sort((left, right) => {
    if (right.priorityScore !== left.priorityScore) return right.priorityScore - left.priorityScore;
    if (right.estimatedRevenueImpact !== left.estimatedRevenueImpact) {
      return right.estimatedRevenueImpact - left.estimatedRevenueImpact;
    }
    if (left.dealStage !== right.dealStage) return right.dealStage.localeCompare(left.dealStage);
    if (left.account !== right.account) return left.account.localeCompare(right.account);
    return left.opportunityId.localeCompare(right.opportunityId);
  });

  scoredDeals.forEach((deal, index) => {
    deal.queueRank = index + 1;
  });

  const repGrouped = new Map<string, DashboardModel["managerRows"][number]>();
  scoredDeals.forEach((deal) => {
    const current =
      repGrouped.get(deal.salesAgent) ??
      {
        salesAgent: deal.salesAgent,
        manager: deal.manager ?? "Unknown",
        regionalOffice: deal.regionalOffice ?? "Unknown",
        hotDeals: 0,
        riskDeals: 0,
        avgScore: 0,
        winRate: deal.salesAgentWinRate,
        pipelineValue: 0
      };

    current.hotDeals += deal.priorityScore >= 75 ? 1 : 0;
    current.riskDeals += deal.freshnessScore <= 0.4 ? 1 : 0;
    current.avgScore += deal.priorityScore;
    current.pipelineValue += deal.estimatedRevenueImpact;
    repGrouped.set(deal.salesAgent, current);
  });

  const managerRows = Array.from(repGrouped.values())
    .map((row) => ({
      ...row,
      avgScore: Math.round((row.avgScore / Math.max(scoredDeals.filter((deal) => deal.salesAgent === row.salesAgent).length, 1)) * 10) / 10
    }))
    .sort((left, right) => right.avgScore - left.avgScore);

  const context: FeatureContext = {
    referenceDate,
    globalWinRate,
    medianWonCycleDays,
    historicalDeals,
    warnings
  };

  return {
    context,
    scoredDeals,
    topDeals: scoredDeals.slice(0, 5),
    managerRows
  };
}
