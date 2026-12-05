"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import citiesData from "@/data/cities.json";
import poolSizesData from "@/data/pool-sizes.json";

export default function CityAndSizeExplorer() {
  const [mode, setMode] = useState<"cities" | "sizes">("cities");
  const [query, setQuery] = useState("");
  const [region, setRegion] = useState("All");

  const filteredCities = useMemo(() => {
    const q = query.trim().toLowerCase();
    return citiesData
      .filter((c) => {
        if (region !== "All" && c.region !== region) return false;
        if (!q) return true;
        return (
          c.city.toLowerCase().includes(q) ||
          c.state.toLowerCase().includes(q) ||
          c.region.toLowerCase().includes(q)
        );
      })
      .slice(0, 18);
  }, [query, region]);

  const filteredSizes = useMemo(() => {
    const q = query.trim().toLowerCase();
    return poolSizesData
      .filter((s) => {
        if (!q) return true;
        return (
          s.label.toLowerCase().includes(q) ||
          s.type.toLowerCase().includes(q) ||
          s.shape.toLowerCase().includes(q)
        );
      })
      .slice(0, 18);
  }, [query]);

  return (
    <section className="wrap py-20">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <span className="eyebrow">US Benchmarks Directory</span>
          <h2 className="section-title mt-3 text-pfcink">
            Explore 120 US Cities &amp; 85 Pool Size Guides
          </h2>
        </div>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => {
              setMode("cities");
              setQuery("");
            }}
            className={`rounded-full px-4 py-2 text-xs font-bold ${
              mode === "cities" ? "bg-[#04121d] text-[#67e8f9]" : "bg-slate-100 text-slate-700"
            }`}
          >
            120 US Cities
          </button>
          <button
            type="button"
            onClick={() => {
              setMode("sizes");
              setQuery("");
            }}
            className={`rounded-full px-4 py-2 text-xs font-bold ${
              mode === "sizes" ? "bg-[#04121d] text-[#67e8f9]" : "bg-slate-100 text-slate-700"
            }`}
          >
            85 Pool Sizes
          </button>
        </div>
      </div>

      <div className="mt-6 flex flex-wrap items-center gap-3">
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder={
            mode === "cities"
              ? "Filter by US city or state (e.g., Phoenix, TX, Miami, Seattle)..."
              : "Filter by pool size or type (e.g., 16x32, 24ft round, fiberglass, stock tank)..."
          }
          className="flex-1 min-w-[240px] rounded-2xl border border-[var(--line)] bg-slate-50 px-4 py-3 text-sm outline-none focus:border-pfccyan"
        />
        {mode === "cities" && (
          <div className="flex flex-wrap gap-1.5">
            {["All", "Southwest", "Southeast", "South", "West", "Midwest", "Northeast"].map((r) => (
              <button
                key={r}
                type="button"
                onClick={() => setRegion(r)}
                className={`rounded-full px-3 py-2 text-xs font-bold ${
                  region === r ? "bg-pfccyan text-white" : "bg-slate-100 text-slate-600"
                }`}
              >
                {r}
              </button>
            ))}
          </div>
        )}
      </div>

      {mode === "cities" ? (
        <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {filteredCities.map((c) => (
            <Link
              key={c.slug}
              href={`/pool-fill-cost-by-city/cost-to-fill-a-pool-in-${c.slug}/`}
              className="card spot p-5"
            >
              <div className="flex items-center justify-between text-xs font-bold text-pfccyandeep">
                <span>{c.region}</span>
                <span>{c.billingUnit}</span>
              </div>
              <h3 className="mt-1 font-display text-lg font-extrabold text-pfcink">
                {c.city}, {c.state}
              </h3>
              <p className="text-xs text-slate-500">
                {c.sewerPoolCreditAvailable ? "✓ Pool sewer credit available" : "Flat/tiered utility billing"}
              </p>
              <div className="mt-3 grid grid-cols-3 gap-2 rounded-xl bg-pfcsky/60 p-2.5 text-center text-[11px]">
                <div>
                  <span className="block text-slate-500">Water/1k</span>
                  <strong className="text-pfcink">${c.waterRatePer1000Gal.toFixed(2)}</strong>
                </div>
                <div>
                  <span className="block text-slate-500">15k Credit</span>
                  <strong className="text-[#059669]">${c.cost15kWithCredit.toFixed(0)}</strong>
                </div>
                <div>
                  <span className="block text-slate-500">Truck/Load</span>
                  <strong className="text-pfcink">${c.avgTruckLoadUsd}</strong>
                </div>
              </div>
            </Link>
          ))}
        </div>
      ) : (
        <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {filteredSizes.map((s) => (
            <Link
              key={s.slug}
              href={`/pool-volume-and-fill-time-by-size/how-many-gallons-and-fill-time-${s.slug}/`}
              className="card spot p-5"
            >
              <div className="flex items-center justify-between text-xs font-bold">
                <span className="text-pfccyandeep uppercase">{s.shape}</span>
                <span className="rounded bg-slate-100 px-2 py-0.5 text-slate-700">
                  {s.gallons.toLocaleString()} gal
                </span>
              </div>
              <h3 className="mt-1.5 font-display text-base font-extrabold text-pfcink">
                {s.label}
              </h3>
              <p className="mt-1 text-xs text-slate-500">{s.dimensionsLabel}</p>
              <div className="mt-3 flex items-center justify-between text-xs text-slate-600 font-semibold">
                <span>8.5 GPM: {s.fillHours8Gpm}h</span>
                <span>14.5 GPM: {s.fillHours14Gpm}h</span>
                <span>{s.tankerLoads6500} loads</span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </section>
  );
}
