export type Tone = "up" | "down" | "neutral";

export type AccountRecord = {
  account: string;
  sector: string;
  yearEstablished: number | null;
  revenue: number | null;
  employees: number | null;
  officeLocation: string;
  subsidiaryOf: string;
};

export type ProductRecord = {
  product: string;
  series: string;
  salesPrice: number | null;
};

export type SalesTeamRecord = {
  salesAgent: string;
  manager: string;
  regionalOffice: string;
};

export type PipelineRecord = {
  opportunityId: string;
  salesAgent: string;
  product: string;
  account: string;
  dealStage: string;
  engageDate: Date | null;
  closeDate: Date | null;
  closeValue: number | null;
};

export type DatasetBundle = {
  accounts: AccountRecord[];
  products: ProductRecord[];
  salesTeams: SalesTeamRecord[];
  salesPipeline: PipelineRecord[];
};

export type FeatureContext = {
  referenceDate: Date;
  globalWinRate: number;
  medianWonCycleDays: number;
  historicalDeals: number;
  warnings: string[];
};

export type ScoredDeal = PipelineRecord &
  Partial<AccountRecord> &
  Partial<ProductRecord> &
  Partial<SalesTeamRecord> & {
    salesAgentWinRate: number;
    managerWinRate: number;
    regionalOfficeWinRate: number;
    productWinRate: number;
    seriesWinRate: number;
    sectorWinRate: number;
    historicalWinSignal: number;
    stageMomentum: number;
    accountFit: number;
    engageDateMissing: boolean;
    ageDays: number | null;
    freshnessScore: number;
    repOpenDeals: number;
    focusCapacity: number;
    estimatedRevenueImpact: number;
    priorityScore: number;
    priorityBand: string;
    whyNow: string;
    nextAction: string;
    queueRank: number;
    scoreBreakdown: Record<string, number>;
  };

export type DashboardModel = {
  context: FeatureContext;
  scoredDeals: ScoredDeal[];
  topDeals: ScoredDeal[];
  managerRows: Array<{
    salesAgent: string;
    manager: string;
    regionalOffice: string;
    hotDeals: number;
    riskDeals: number;
    avgScore: number;
    winRate: number;
    pipelineValue: number;
  }>;
};
