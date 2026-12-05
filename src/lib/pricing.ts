import pricing from "@/data/pricing.json";

export type PoolShape = "rectangular" | "round" | "oval" | "kidney" | "l-shape" | "spa";

export function calculatePoolGallons(opts: {
  shape: PoolShape;
  lengthFt: number;
  widthFt: number;
  shallowFt: number;
  deepFt: number;
  fillPercent?: number;
}): {
  avgDepthFt: number;
  fullGallons: number;
  fillGallons: number;
  surfaceSqFt: number;
} {
  const avgDepthFt = Math.max(0.5, (opts.shallowFt + opts.deepFt) / 2);
  let fullGallons = 0;
  let surfaceSqFt = 0;

  if (opts.shape === "round") {
    const d = Math.max(2, opts.lengthFt);
    surfaceSqFt = Math.PI * Math.pow(d / 2, 2);
    fullGallons = Math.pow(d, 2) * avgDepthFt * pricing.volumeMultipliers.round;
  } else if (opts.shape === "oval") {
    surfaceSqFt = Math.PI * (opts.lengthFt / 2) * (opts.widthFt / 2);
    fullGallons = opts.lengthFt * opts.widthFt * avgDepthFt * pricing.volumeMultipliers.oval;
  } else if (opts.shape === "kidney") {
    surfaceSqFt = opts.lengthFt * opts.widthFt * 0.85;
    fullGallons = opts.lengthFt * opts.widthFt * avgDepthFt * pricing.volumeMultipliers.kidney;
  } else if (opts.shape === "l-shape") {
    // Approximate L-shape as main rectangle + 35% wing
    surfaceSqFt = opts.lengthFt * opts.widthFt * 1.25;
    fullGallons = surfaceSqFt * avgDepthFt * pricing.volumeMultipliers.rectangular;
  } else {
    surfaceSqFt = opts.lengthFt * opts.widthFt;
    fullGallons = surfaceSqFt * avgDepthFt * pricing.volumeMultipliers.rectangular;
  }

  const pct = Math.min(100, Math.max(1, opts.fillPercent ?? 100)) / 100;
  return {
    avgDepthFt: Number(avgDepthFt.toFixed(2)),
    fullGallons: Math.round(fullGallons),
    fillGallons: Math.round(fullGallons * pct),
    surfaceSqFt: Math.round(surfaceSqFt),
  };
}

export function calculateFillCostAndTime(opts: {
  gallons: number;
  waterRatePer1000: number;
  sewerRatePer1000: number;
  applySewerCredit: boolean;
  hoseGpm: number;
  isPrivateWell: boolean;
  truckLoadUsd: number;
  truckLoadGallons?: number;
}): {
  waterCostUsd: number;
  sewerCostUsd: number;
  totalHoseCostUsd: number;
  sewerSavingsUsd: number;
  fillHours: number;
  fillDays: number;
  tankerLoadsNeeded: number;
  tankerTotalUsd: number;
  tankerUnloadHours: number;
  hybridCostUsd: number;
  hybridHours: number;
} {
  const kgal = opts.gallons / 1000;
  const wellCost = kgal * pricing.wellPump.costPer1000Gal;
  const waterCostUsd = opts.isPrivateWell ? wellCost : kgal * opts.waterRatePer1000;
  const fullSewer = opts.isPrivateWell ? 0 : kgal * opts.sewerRatePer1000;
  const sewerCostUsd = opts.applySewerCredit ? 0 : fullSewer;
  const totalHoseCostUsd = waterCostUsd + sewerCostUsd;
  const sewerSavingsUsd = opts.applySewerCredit ? fullSewer : 0;

  const gpm = Math.max(1, opts.hoseGpm);
  const fillHours = opts.gallons / (gpm * 60);
  const fillDays = fillHours / 24;

  const loadCap = opts.truckLoadGallons ?? pricing.waterTruckBenchmarks.typicalLoadGallons;
  const tankerLoadsNeeded = Math.max(1, Math.ceil(opts.gallons / loadCap));
  const tankerTotalUsd = tankerLoadsNeeded * opts.truckLoadUsd;
  const tankerUnloadHours = (tankerLoadsNeeded * pricing.waterTruckBenchmarks.unloadMinutesPerLoad) / 60;

  // Hybrid: 1 water truck load + remaining gallons by hose
  const remainingGal = Math.max(0, opts.gallons - loadCap);
  const remKgal = remainingGal / 1000;
  const remHoseCost = opts.isPrivateWell
    ? remKgal * pricing.wellPump.costPer1000Gal
    : remKgal * (opts.waterRatePer1000 + (opts.applySewerCredit ? 0 : opts.sewerRatePer1000));
  const hybridCostUsd = opts.truckLoadUsd + remHoseCost;
  const hybridHours = 0.75 + remainingGal / (gpm * 60);

  return {
    waterCostUsd: Number(waterCostUsd.toFixed(2)),
    sewerCostUsd: Number(sewerCostUsd.toFixed(2)),
    totalHoseCostUsd: Number(totalHoseCostUsd.toFixed(2)),
    sewerSavingsUsd: Number(sewerSavingsUsd.toFixed(2)),
    fillHours: Number(fillHours.toFixed(1)),
    fillDays: Number(fillDays.toFixed(2)),
    tankerLoadsNeeded,
    tankerTotalUsd: Number(tankerTotalUsd.toFixed(2)),
    tankerUnloadHours: Number(tankerUnloadHours.toFixed(1)),
    hybridCostUsd: Number(hybridCostUsd.toFixed(2)),
    hybridHours: Number(hybridHours.toFixed(1)),
  };
}

export function calculateSeasonalMaintenance(opts: {
  surfaceSqFt: number;
  gallons: number;
  evapInchesPerWeek: number;
  swimMonths: number;
  hasSolarCover: boolean;
  combinedWaterRatePer1000: number;
  pumpType: "variable" | "single";
  kwhRate: number;
  sanitizer: "chlorine" | "salt";
  serviceMode: "diy" | "pro";
}): {
  weeklyEvapGallons: number;
  monthlyEvapCostUsd: number;
  monthlyPumpElectricUsd: number;
  monthlyChemicalOrServiceUsd: number;
  totalMonthlyUsd: number;
  totalSeasonUsd: number;
  annualSolarWaterSavedGal: number;
} {
  // Gallons lost = surfaceSqFt * (inches / 12) * 7.48052
  const coverFactor = opts.hasSolarCover ? 1 - pricing.seasonalBenchmarks.solarCoverEvapReduction : 1;
  const rawWeeklyGal = opts.surfaceSqFt * (opts.evapInchesPerWeek / 12) * 7.48052;
  const weeklyEvapGallons = Math.round(rawWeeklyGal * coverFactor);
  const monthlyEvapGallons = weeklyEvapGallons * 4.33;
  const monthlyEvapCostUsd = (monthlyEvapGallons / 1000) * opts.combinedWaterRatePer1000;

  const basePumpKwh =
    opts.pumpType === "variable"
      ? pricing.seasonalBenchmarks.variableSpeedPumpMonthlyKwh
      : pricing.seasonalBenchmarks.singleSpeedPumpMonthlyKwh;
  const volumeScale = Math.max(0.55, Math.min(1.6, opts.gallons / 16000));
  const monthlyPumpElectricUsd = basePumpKwh * volumeScale * opts.kwhRate;

  const chemBase =
    opts.sanitizer === "salt"
      ? pricing.seasonalBenchmarks.saltCellAmortizedMonthly
      : pricing.seasonalBenchmarks.diyMonthlyChemicalsAvg * volumeScale;
  const monthlyChemicalOrServiceUsd =
    opts.serviceMode === "pro" ? pricing.seasonalBenchmarks.proWeeklyServiceMonthly : chemBase;

  const totalMonthlyUsd = monthlyEvapCostUsd + monthlyPumpElectricUsd + monthlyChemicalOrServiceUsd;
  const totalSeasonUsd = totalMonthlyUsd * opts.swimMonths;

  const savedPerWeekGal = rawWeeklyGal * pricing.seasonalBenchmarks.solarCoverEvapReduction;
  const annualSolarWaterSavedGal = Math.round(savedPerWeekGal * 4.33 * opts.swimMonths);

  return {
    weeklyEvapGallons,
    monthlyEvapCostUsd: Number(monthlyEvapCostUsd.toFixed(2)),
    monthlyPumpElectricUsd: Number(monthlyPumpElectricUsd.toFixed(2)),
    monthlyChemicalOrServiceUsd: Number(monthlyChemicalOrServiceUsd.toFixed(2)),
    totalMonthlyUsd: Number(totalMonthlyUsd.toFixed(2)),
    totalSeasonUsd: Number(totalSeasonUsd.toFixed(2)),
    annualSolarWaterSavedGal,
  };
}
