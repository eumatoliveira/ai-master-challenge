import type {
  AccountRecord,
  DatasetBundle,
  PipelineRecord,
  ProductRecord,
  SalesTeamRecord
} from "../domain/types";

type CsvRow = Record<string, string>;

const DATA_FILES = {
  accounts: "/data/accounts.csv",
  products: "/data/products.csv",
  salesTeams: "/data/sales_teams.csv",
  salesPipeline: "/data/sales_pipeline.csv"
} as const;

function parseCsv(text: string): CsvRow[] {
  const lines = text.trim().split(/\r?\n/);
  if (lines.length === 0) {
    return [];
  }

  const headers = lines[0].split(",").map((value) => value.trim());
  return lines.slice(1).map((line) => {
    const values = line.split(",");
    return headers.reduce<CsvRow>((record, header, index) => {
      record[header] = values[index]?.trim() ?? "";
      return record;
    }, {});
  });
}

function toNumber(value: string): number | null {
  if (!value) {
    return null;
  }
  const parsed = Number(value);
  return Number.isFinite(parsed) ? parsed : null;
}

function toDate(value: string): Date | null {
  if (!value) {
    return null;
  }
  const parsed = new Date(value);
  return Number.isNaN(parsed.getTime()) ? null : parsed;
}

async function fetchCsv(path: string): Promise<CsvRow[]> {
  const response = await fetch(path);
  if (!response.ok) {
    throw new Error(`Failed to fetch ${path}: ${response.status}`);
  }
  return parseCsv(await response.text());
}

export async function loadDataset(): Promise<DatasetBundle> {
  const [accountsRows, productRows, salesTeamRows, pipelineRows] = await Promise.all([
    fetchCsv(DATA_FILES.accounts),
    fetchCsv(DATA_FILES.products),
    fetchCsv(DATA_FILES.salesTeams),
    fetchCsv(DATA_FILES.salesPipeline)
  ]);

  const accounts: AccountRecord[] = accountsRows.map((row) => ({
    account: row.account,
    sector: row.sector,
    yearEstablished: toNumber(row.year_established),
    revenue: toNumber(row.revenue),
    employees: toNumber(row.employees),
    officeLocation: row.office_location,
    subsidiaryOf: row.subsidiary_of
  }));

  const products: ProductRecord[] = productRows.map((row) => ({
    product: row.product,
    series: row.series,
    salesPrice: toNumber(row.sales_price)
  }));

  const salesTeams: SalesTeamRecord[] = salesTeamRows.map((row) => ({
    salesAgent: row.sales_agent,
    manager: row.manager,
    regionalOffice: row.regional_office
  }));

  const salesPipeline: PipelineRecord[] = pipelineRows.map((row) => ({
    opportunityId: row.opportunity_id,
    salesAgent: row.sales_agent,
    product: row.product,
    account: row.account,
    dealStage: row.deal_stage,
    engageDate: toDate(row.engage_date),
    closeDate: toDate(row.close_date),
    closeValue: toNumber(row.close_value)
  }));

  return { accounts, products, salesTeams, salesPipeline };
}
