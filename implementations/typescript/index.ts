// Executive BI Gross Margin, EBITDA & Runway Engine — TypeScript Reference Implementation (executive-bi-financial-analytics)

export interface FinancialKpi {
  grossMarginPct: number;
  ebitdaMarginPct: number;
  runwayMonths: number;
  marginAlert: boolean;
}

export interface SafetyKpi {
  trir: number;
  ltir: number;
  highRisk: boolean;
}

export function computeFinancialKpis(
  revenue: number,
  cogs: number,
  opex: number,
  cashBalance: number,
  monthlyBurn: number,
  targetMarginPct = 65.0,
): FinancialKpi {
  const grossMarginPct = revenue <= 0 ? 0 : ((revenue - cogs) / revenue) * 100;
  const ebitdaMarginPct = revenue <= 0 ? 0 : ((revenue - cogs - opex) / revenue) * 100;
  const runwayMonths = monthlyBurn <= 0 ? 999 : cashBalance / monthlyBurn;
  return {
    grossMarginPct,
    ebitdaMarginPct,
    runwayMonths,
    marginAlert: grossMarginPct < targetMarginPct,
  };
}

export function computeSafetyKpis(
  recordableIncidents: number,
  lostTimeIncidents: number,
  hoursWorked: number,
  maxTrir = 2.0,
): SafetyKpi {
  const trir = hoursWorked <= 0 ? 0 : (recordableIncidents * 200000) / hoursWorked;
  const ltir = hoursWorked <= 0 ? 0 : (lostTimeIncidents * 200000) / hoursWorked;
  return { trir, ltir, highRisk: trir > maxTrir };
}
