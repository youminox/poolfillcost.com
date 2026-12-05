"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import citiesData from "@/data/cities.json";
import poolSizesData from "@/data/pool-sizes.json";
import pricing from "@/data/pricing.json";
import {
  calculateFillCostAndTime,
  calculatePoolGallons,
  calculateSeasonalMaintenance,
  type PoolShape,
} from "@/lib/pricing";
import { getContextualAmazonProducts } from "@/lib/amazon";
import AmazonAffiliateBox from "./AmazonAffiliateBox";
import OpenChatButton from "./OpenChatButton";

type CalcTab = "fill" | "truck" | "maintenance";

export default function CalculatorWidget({
  defaultTab = "fill",
}: {
  defaultTab?: CalcTab;
}) {
  const [tab, setTab] = useState<CalcTab>(defaultTab);

  // Pool Dimensions State
  const [presetSlug, setPresetSlug] = useState<string>("custom");
  const [shape, setShape] = useState<PoolShape>("rectangular");
  const [lengthFt, setLengthFt] = useState<number>(32);
  const [widthFt, setWidthFt] = useState<number>(16);
  const [shallowFt, setShallowFt] = useState<number>(3.5);
  const [deepFt, setDeepFt] = useState<number>(6.0);
  const [fillPercent, setFillPercent] = useState<number>(100);

  // Water Utility & Hose State
  const [citySlug, setCitySlug] = useState<string>("phoenix-az");
  const [isPrivateWell, setIsPrivateWell] = useState<boolean>(false);
  const [applySewerCredit, setApplySewerCredit] = useState<boolean>(false);
  const [customWaterRate, setCustomWaterRate] = useState<number>(5.85);
  const [customSewerRate, setCustomSewerRate] = useState<number>(4.90);
  const [hoseGpm, setHoseGpm] = useState<number>(8.5);
  const [truckLoadUsd, setTruckLoadUsd] = useState<number>(395);

  // Maintenance State
  const [hasSolarCover, setHasSolarCover] = useState<boolean>(false);
  const [pumpType, setPumpType] = useState<"variable" | "single">("variable");
  const [sanitizer, setSanitizer] = useState<"chlorine" | "salt">("chlorine");
  const [serviceMode, setServiceMode] = useState<"diy" | "pro">("diy");
  const [kwhRate, setKwhRate] = useState<number>(0.17);

  const activeCity = useMemo(
    () => citiesData.find((c) => c.slug === citySlug) || citiesData[0],
    [citySlug]
  );

  const handleCityChange = (slug: string) => {
    setCitySlug(slug);
    const c = citiesData.find((x) => x.slug === slug);
    if (c) {
      setCustomWaterRate(c.waterRatePer1000Gal);
      setCustomSewerRate(c.sewerRatePer1000Gal);
      setTruckLoadUsd(c.avgTruckLoadUsd);
    }
  };

  const handleSizePreset = (slug: string) => {
    setPresetSlug(slug);
    const sz = poolSizesData.find((s) => s.slug === slug);
    if (sz) {
      setShape(sz.shape as PoolShape);
      setShallowFt(sz.shallowFt);
      setDeepFt(sz.deepFt);
      if (sz.shape === "round") {
        const d = Math.round(Math.sqrt(sz.gallons / (sz.avgDepthFt * 5.87519)));
        setLengthFt(d);
        setWidthFt(d);
      } else {
        const m = sz.shape === "oval" ? 6.08 : sz.shape === "kidney" ? 6.73247 : 7.48052;
        const area = sz.gallons / (sz.avgDepthFt * m);
        const w = Math.max(6, Math.round(Math.sqrt(area / 2)));
        const l = Math.max(8, Math.round(area / w));
        setLengthFt(l);
        setWidthFt(w);
      }
    }
  };

  const vol = useMemo(
    () =>
      calculatePoolGallons({
        shape,
        lengthFt,
        widthFt,
        shallowFt,
        deepFt,
        fillPercent,
      }),
    [shape, lengthFt, widthFt, shallowFt, deepFt, fillPercent]
  );

  const fillOut = useMemo(
    () =>
      calculateFillCostAndTime({
        gallons: vol.fillGallons,
        waterRatePer1000: customWaterRate,
        sewerRatePer1000: customSewerRate,
        applySewerCredit,
        hoseGpm,
        isPrivateWell,
        truckLoadUsd,
      }),
    [
      vol.fillGallons,
      customWaterRate,
      customSewerRate,
      applySewerCredit,
      hoseGpm,
      isPrivateWell,
      truckLoadUsd,
    ]
  );

  const maintOut = useMemo(
    () =>
      calculateSeasonalMaintenance({
        surfaceSqFt: vol.surfaceSqFt,
        gallons: vol.fullGallons,
        evapInchesPerWeek: activeCity.evapInchesPerWeek,
        swimMonths: activeCity.swimSeasonMonths,
        hasSolarCover,
        combinedWaterRatePer1000: applySewerCredit
          ? customWaterRate
          : customWaterRate + customSewerRate,
        pumpType,
        kwhRate,
        sanitizer,
        serviceMode,
      }),
    [
      vol.surfaceSqFt,
      vol.fullGallons,
      activeCity,
      hasSolarCover,
      applySewerCredit,
      customWaterRate,
      customSewerRate,
      pumpType,
      kwhRate,
      sanitizer,
      serviceMode,
    ]
  );

  const contextualGear = useMemo(() => {
    if (tab === "maintenance") {
      return getContextualAmazonProducts({
        productIds: [
          "sun2solar-12mil-rect-16x32",
          "taylor-k2006c-fas-dpd-kit",
          "pool-sentry-m3000-leveler",
        ],
        count: 3,
      });
    }
    if (isPrivateWell || tab === "truck") {
      return getContextualAmazonProducts({
        productIds: [
          "pleatco-purestart-hose-prefilter",
          "jacks-magic-purple-stuff",
          "taylor-k2006c-fas-dpd-kit",
        ],
        count: 3,
      });
    }
    return getContextualAmazonProducts({
      productIds: [
        "restmo-brass-water-flow-meter",
        "orbit-bhyve-xd-smart-timer",
        "flexzilla-3-4-garden-hose-50ft",
      ],
      count: 3,
    });
  }, [tab, isPrivateWell]);

  return (
    <div id="calculator" className="rounded-3xl border border-[var(--line)] bg-white p-5 sm:p-8 shadow-[0_28px_70px_-38px_rgba(2,132,199,0.35)]">
      {/* Mode Tabs */}
      <div className="flex flex-wrap gap-2 border-b border-[var(--line)] pb-5">
        <button
          type="button"
          onClick={() => setTab("fill")}
          className={`rounded-full px-4 py-2 text-xs sm:text-sm font-bold transition ${
            tab === "fill"
              ? "bg-[#04121d] text-[#67e8f9] shadow"
              : "bg-slate-100 text-slate-700 hover:bg-slate-200"
          }`}
        >
          1. Pool Volume &amp; Fill Cost
        </button>
        <button
          type="button"
          onClick={() => setTab("truck")}
          className={`rounded-full px-4 py-2 text-xs sm:text-sm font-bold transition ${
            tab === "truck"
              ? "bg-[#04121d] text-[#67e8f9] shadow"
              : "bg-slate-100 text-slate-700 hover:bg-slate-200"
          }`}
        >
          2. Garden Hose vs. Water Truck
        </button>
        <button
          type="button"
          onClick={() => setTab("maintenance")}
          className={`rounded-full px-4 py-2 text-xs sm:text-sm font-bold transition ${
            tab === "maintenance"
              ? "bg-[#04121d] text-[#67e8f9] shadow"
              : "bg-slate-100 text-slate-700 hover:bg-slate-200"
          }`}
        >
          3. Seasonal Maintenance Cost
        </button>
      </div>

      <div className="mt-6 grid gap-8 lg:grid-cols-[1.05fr_1fr]">
        {/* Inputs */}
        <div className="space-y-5">
          <div className="grid gap-3 sm:grid-cols-2">
            <label className="block text-xs font-bold text-slate-700">
              Pool Size Preset (85 US Sizes)
              <select
                value={presetSlug}
                onChange={(e) => handleSizePreset(e.target.value)}
                className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3 py-2.5 text-sm font-semibold text-pfcink"
              >
                <option value="custom">Custom Dimensions Below</option>
                {poolSizesData.map((sz) => (
                  <option key={sz.slug} value={sz.slug}>
                    {sz.label} ({sz.gallons.toLocaleString()} gal)
                  </option>
                ))}
              </select>
            </label>

            <label className="block text-xs font-bold text-slate-700">
              Pool Shape
              <select
                value={shape}
                onChange={(e) => {
                  setPresetSlug("custom");
                  setShape(e.target.value as PoolShape);
                }}
                className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3 py-2.5 text-sm font-semibold text-pfcink"
              >
                <option value="rectangular">Rectangular / Lap</option>
                <option value="round">Round / Circular</option>
                <option value="oval">Oval / Roman End</option>
                <option value="kidney">Kidney / Freeform</option>
                <option value="l-shape">L-Shape Inground</option>
                <option value="spa">Hot Tub / Plunge Pool</option>
              </select>
            </label>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
            <label className="block text-xs font-bold text-slate-700">
              {shape === "round" ? "Diameter (ft)" : "Length (ft)"}
              <input
                type="number"
                min={4}
                max={75}
                value={lengthFt}
                onChange={(e) => {
                  setPresetSlug("custom");
                  setLengthFt(Number(e.target.value) || 10);
                }}
                className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
              />
            </label>
            {shape !== "round" && (
              <label className="block text-xs font-bold text-slate-700">
                Width (ft)
                <input
                  type="number"
                  min={4}
                  max={50}
                  value={widthFt}
                  onChange={(e) => {
                    setPresetSlug("custom");
                    setWidthFt(Number(e.target.value) || 10);
                  }}
                  className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
                />
              </label>
            )}
            <label className="block text-xs font-bold text-slate-700">
              Shallow Depth (ft)
              <input
                type="number"
                step="0.5"
                min={1}
                max={12}
                value={shallowFt}
                onChange={(e) => setShallowFt(Number(e.target.value) || 3)}
                className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
              />
            </label>
            <label className="block text-xs font-bold text-slate-700">
              Deep Depth (ft)
              <input
                type="number"
                step="0.5"
                min={1}
                max={14}
                value={deepFt}
                onChange={(e) => setDeepFt(Number(e.target.value) || 5)}
                className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
              />
            </label>
          </div>

          <div className="grid gap-3 sm:grid-cols-2">
            <label className="block text-xs font-bold text-slate-700">
              US City Utility Rate (120 Cities)
              <select
                value={citySlug}
                onChange={(e) => handleCityChange(e.target.value)}
                className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3 py-2.5 text-sm font-semibold text-pfcink"
              >
                {citiesData.map((c) => (
                  <option key={c.slug} value={c.slug}>
                    {c.city}, {c.state} (${c.waterRatePer1000Gal.toFixed(2)} water / ${c.sewerRatePer1000Gal.toFixed(2)} sewer)
                  </option>
                ))}
              </select>
            </label>

            <label className="block text-xs font-bold text-slate-700">
              Garden Hose Flow Preset (GPM)
              <select
                value={hoseGpm}
                onChange={(e) => setHoseGpm(Number(e.target.value))}
                className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3 py-2.5 text-sm font-semibold text-pfcink"
              >
                {pricing.hoseFlowPresets.map((p) => (
                  <option key={p.id} value={p.gpm}>
                    {p.label} ({p.gpm} GPM)
                  </option>
                ))}
              </select>
            </label>
          </div>

          {tab !== "maintenance" ? (
            <>
              <div className="grid grid-cols-3 gap-3">
                <label className="block text-xs font-bold text-slate-700">
                  Water ($/1k gal)
                  <input
                    type="number"
                    step="0.1"
                    min={0}
                    value={customWaterRate}
                    disabled={isPrivateWell}
                    onChange={(e) => setCustomWaterRate(Number(e.target.value) || 0)}
                    className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink disabled:opacity-45"
                  />
                </label>
                <label className="block text-xs font-bold text-slate-700">
                  Sewer ($/1k gal)
                  <input
                    type="number"
                    step="0.1"
                    min={0}
                    value={customSewerRate}
                    disabled={isPrivateWell || applySewerCredit}
                    onChange={(e) => setCustomSewerRate(Number(e.target.value) || 0)}
                    className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink disabled:opacity-45"
                  />
                </label>
                <label className="block text-xs font-bold text-slate-700">
                  Fill %
                  <select
                    value={fillPercent}
                    onChange={(e) => setFillPercent(Number(e.target.value))}
                    className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-2.5 py-2 text-sm font-bold text-pfcink"
                  >
                    <option value={100}>100% Full</option>
                    <option value={50}>50% CYA Drain</option>
                    <option value={30}>30% Partial</option>
                    <option value={10}>10% Top-Off</option>
                  </select>
                </label>
              </div>

              <div className="flex flex-wrap gap-3 pt-1">
                <label className="inline-flex items-center gap-2 rounded-xl border border-[var(--line)] bg-slate-50 px-3 py-2 text-xs font-bold text-slate-700 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={applySewerCredit}
                    disabled={isPrivateWell}
                    onChange={(e) => setApplySewerCredit(e.target.checked)}
                    className="accent-[#0284c7]"
                  />
                  Apply Utility Pool-Fill Sewer Credit
                </label>
                <label className="inline-flex items-center gap-2 rounded-xl border border-[var(--line)] bg-slate-50 px-3 py-2 text-xs font-bold text-slate-700 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={isPrivateWell}
                    onChange={(e) => setIsPrivateWell(e.target.checked)}
                    className="accent-[#0284c7]"
                  />
                  Private Well Water (~$0.25/1k gal elec)
                </label>
              </div>

              {tab === "truck" && (
                <label className="block text-xs font-bold text-slate-700">
                  Local Bulk Water Truck Quote ($ per 6,500-gallon load)
                  <input
                    type="number"
                    step="10"
                    min={150}
                    max={1500}
                    value={truckLoadUsd}
                    onChange={(e) => setTruckLoadUsd(Number(e.target.value) || 385)}
                    className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
                  />
                </label>
              )}
            </>
          ) : (
            <div className="grid gap-3 sm:grid-cols-2">
              <label className="block text-xs font-bold text-slate-700">
                Pool Pump Type
                <select
                  value={pumpType}
                  onChange={(e) => setPumpType(e.target.value as "variable" | "single")}
                  className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
                >
                  <option value="variable">Variable-Speed Pump (~135 kWh/mo)</option>
                  <option value="single">Single-Speed Pump (~420 kWh/mo)</option>
                </select>
              </label>
              <label className="block text-xs font-bold text-slate-700">
                Sanitizer &amp; Upkeep Mode
                <select
                  value={`${sanitizer}-${serviceMode}`}
                  onChange={(e) => {
                    const [san, svc] = e.target.value.split("-");
                    setSanitizer(san as "chlorine" | "salt");
                    setServiceMode(svc as "diy" | "pro");
                  }}
                  className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
                >
                  <option value="chlorine-diy">DIY Liquid Chlorine / Tabs</option>
                  <option value="salt-diy">DIY Saltwater Generator</option>
                  <option value="chlorine-pro">Weekly Pro Pool Service</option>
                </select>
              </label>
              <label className="block text-xs font-bold text-slate-700">
                Home Electricity ($/kWh)
                <input
                  type="number"
                  step="0.01"
                  min={0.07}
                  max={0.6}
                  value={kwhRate}
                  onChange={(e) => setKwhRate(Number(e.target.value) || 0.17)}
                  className="mt-1 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-pfcink"
                />
              </label>
              <label className="inline-flex items-center gap-2 rounded-xl border border-[#10b981]/40 bg-emerald-50/70 px-3 py-2.5 text-xs font-bold text-emerald-900 cursor-pointer self-end">
                <input
                  type="checkbox"
                  checked={hasSolarCover}
                  onChange={(e) => setHasSolarCover(e.target.checked)}
                  className="accent-[#059669]"
                />
                Use 12-Mil Solar Cover (-78% Evap)
              </label>
            </div>
          )}
        </div>

        {/* Results Panel */}
        <div className="flex flex-col justify-between rounded-2xl bg-gradient-to-br from-[#04121d] to-[#082f49] p-6 text-white">
          <div>
            <div className="flex items-center justify-between gap-2 text-[11px] font-bold uppercase tracking-wider text-[#67e8f9]">
              <span>
                {activeCity.city}, {activeCity.state} · {vol.avgDepthFt} ft Avg Depth
              </span>
              <span>{activeCity.billingUnit}</span>
            </div>

            {tab === "fill" && (
              <>
                <div className="mt-4 grid grid-cols-2 gap-4">
                  <div className="rounded-xl bg-white/10 p-4">
                    <p className="text-[11px] uppercase text-white/65">Fill Volume</p>
                    <p className="mt-1 font-display text-2xl sm:text-3xl font-extrabold text-white">
                      {vol.fillGallons.toLocaleString()}
                    </p>
                    <p className="text-xs text-[#67e8f9]">US Gallons</p>
                  </div>
                  <div className="rounded-xl bg-white/10 p-4">
                    <p className="text-[11px] uppercase text-white/65">Hose Fill Cost</p>
                    <p className="mt-1 font-display text-2xl sm:text-3xl font-extrabold text-[#34d399]">
                      ${fillOut.totalHoseCostUsd.toFixed(2)}
                    </p>
                    <p className="text-xs text-white/75">
                      {fillOut.fillHours} hrs ({fillOut.fillDays} days)
                    </p>
                  </div>
                </div>
                <dl className="mt-4 space-y-2 text-xs text-white/80">
                  <div className="flex justify-between border-b border-white/10 pb-1.5">
                    <dt>Water Charge ({isPrivateWell ? "Well Pump Elec" : "Municipal"})</dt>
                    <dd className="font-bold text-white">${fillOut.waterCostUsd.toFixed(2)}</dd>
                  </div>
                  <div className="flex justify-between border-b border-white/10 pb-1.5">
                    <dt>Sewer Charge {applySewerCredit ? "(Waived by Credit)" : ""}</dt>
                    <dd className="font-bold text-white">${fillOut.sewerCostUsd.toFixed(2)}</dd>
                  </div>
                  <div className="flex justify-between border-b border-white/10 pb-1.5">
                    <dt>Sewer Credit Potential Savings</dt>
                    <dd className="font-bold text-[#67e8f9]">
                      {activeCity.sewerPoolCreditAvailable
                        ? `$${((vol.fillGallons / 1000) * customSewerRate).toFixed(2)} available`
                        : "Check local utility"}
                    </dd>
                  </div>
                  <div className="flex justify-between">
                    <dt>Water Delivery Truck Estimate ({fillOut.tankerLoadsNeeded} loads)</dt>
                    <dd className="font-bold text-amber-300">
                      ${fillOut.tankerTotalUsd.toFixed(0)} (~{fillOut.tankerUnloadHours} hrs)
                    </dd>
                  </div>
                </dl>
              </>
            )}

            {tab === "truck" && (
              <>
                <div className="mt-4 grid grid-cols-2 gap-3">
                  <div className="rounded-xl bg-white/10 p-4">
                    <p className="text-[11px] uppercase text-[#67e8f9]">Garden Hose Fill</p>
                    <p className="mt-1 font-display text-2xl font-extrabold text-white">
                      ${fillOut.totalHoseCostUsd.toFixed(2)}
                    </p>
                    <p className="text-xs text-white/70">{fillOut.fillHours} hrs @ {hoseGpm} GPM</p>
                  </div>
                  <div className="rounded-xl bg-white/10 p-4">
                    <p className="text-[11px] uppercase text-amber-300">
                      Water Truck ({fillOut.tankerLoadsNeeded} loads)
                    </p>
                    <p className="mt-1 font-display text-2xl font-extrabold text-amber-300">
                      ${fillOut.tankerTotalUsd.toFixed(0)}
                    </p>
                    <p className="text-xs text-white/70">~{fillOut.tankerUnloadHours} hrs total unload</p>
                  </div>
                </div>
                <div className="mt-4 rounded-xl border border-[#06b6d4]/40 bg-[#06b6d4]/10 p-3.5 text-xs leading-relaxed">
                  <p className="font-bold text-[#67e8f9]">
                    Hybrid Split Option (1 Truck + Hose): ${fillOut.hybridCostUsd.toFixed(0)} ({fillOut.hybridHours} hrs)
                  </p>
                  <p className="mt-1 text-white/80">
                    {isPrivateWell
                      ? "Private well detected: ordering at least 1 bulk truck protects your well pump from overheating and cuts iron staining."
                      : fillOut.tankerTotalUsd - fillOut.totalHoseCostUsd > 250
                      ? `Your hose saves ~$${(fillOut.tankerTotalUsd - fillOut.totalHoseCostUsd).toFixed(0)} over full tanker delivery—use a 3/4" hose & flow meter unless settling a new vinyl liner.`
                      : "Narrow price gap! A water truck finishes days faster and avoids Tier-4 drought penalties."}
                  </p>
                </div>
              </>
            )}

            {tab === "maintenance" && (
              <>
                <div className="mt-4 grid grid-cols-2 gap-4">
                  <div className="rounded-xl bg-white/10 p-4">
                    <p className="text-[11px] uppercase text-white/65">Monthly Upkeep</p>
                    <p className="mt-1 font-display text-2xl sm:text-3xl font-extrabold text-[#34d399]">
                      ${maintOut.totalMonthlyUsd.toFixed(0)}/mo
                    </p>
                    <p className="text-xs text-white/75">
                      {maintOut.weeklyEvapGallons.toLocaleString()} gal/wk evap
                    </p>
                  </div>
                  <div className="rounded-xl bg-white/10 p-4">
                    <p className="text-[11px] uppercase text-white/65">
                      Season ({activeCity.swimSeasonMonths} mo)
                    </p>
                    <p className="mt-1 font-display text-2xl sm:text-3xl font-extrabold text-white">
                      ${maintOut.totalSeasonUsd.toFixed(0)}
                    </p>
                    <p className="text-xs text-[#67e8f9]">
                      {hasSolarCover
                        ? "Solar cover active"
                        : `Save ${maintOut.annualSolarWaterSavedGal.toLocaleString()} gal w/ cover`}
                    </p>
                  </div>
                </div>
                <dl className="mt-4 space-y-2 text-xs text-white/80">
                  <div className="flex justify-between border-b border-white/10 pb-1.5">
                    <dt>Evaporation Refill Water</dt>
                    <dd className="font-bold text-white">${maintOut.monthlyEvapCostUsd.toFixed(2)}/mo</dd>
                  </div>
                  <div className="flex justify-between border-b border-white/10 pb-1.5">
                    <dt>Pool Pump Electricity</dt>
                    <dd className="font-bold text-white">${maintOut.monthlyPumpElectricUsd.toFixed(2)}/mo</dd>
                  </div>
                  <div className="flex justify-between">
                    <dt>{serviceMode === "pro" ? "Weekly Pool Service" : "Chemicals / Salt Cell"}</dt>
                    <dd className="font-bold text-white">${maintOut.monthlyChemicalOrServiceUsd.toFixed(2)}/mo</dd>
                  </div>
                </dl>
              </>
            )}
          </div>

          <div className="mt-5 flex flex-wrap items-center justify-between gap-2 border-t border-white/15 pt-4 text-xs">
            <Link
              href={`/pool-fill-cost-by-city/cost-to-fill-a-pool-in-${activeCity.slug}/`}
              className="font-bold text-[#67e8f9] hover:underline"
            >
              Read {activeCity.city} Rate Guide →
            </Link>
            <OpenChatButton
              className="rounded-full bg-white/15 px-3.5 py-1.5 text-xs font-bold text-white hover:bg-white/25 transition"
              prompt={`Pool ${vol.fillGallons} gal in ${activeCity.city}, ${activeCity.state}: advise on sewer credit and Amazon meter/test kit.`}
            >
              Ask AI About This Pool
            </OpenChatButton>
          </div>
        </div>
      </div>

      {/* Contextual Amazon Recommendations right below calculator */}
      <div className="mt-6">
        <AmazonAffiliateBox
          variant="compact"
          sectionTitle="Recommended Gear for This Fill"
          products={contextualGear}
          source={`calc-${tab}`}
        />
      </div>
    </div>
  );
}
