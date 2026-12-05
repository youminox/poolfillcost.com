"use client";

import Link from "next/link";
import { useState } from "react";

export interface OrbitFactor {
  k: string;
  name: string;
  impact: string;
  d: string;
  href: string;
}

const FACTORS: OrbitFactor[] = [
  {
    k: "rate",
    name: "City Water $/1k",
    impact: "$4 – $22 / 1k gal",
    d: "Municipal rates billed per CCF (748 gal) or 1,000 gal escalate sharply in summer conservation tiers if you fill all at once.",
    href: "/pool-fill-cost-by-city/",
  },
  {
    k: "sewer",
    name: "Sewer Credit",
    impact: "-45% to -65%",
    d: "Many US utilities waive wastewater charges on pool fills if you submit a hose flow meter photo or pre-register your fill date.",
    href: "/utility-sewer-credits-and-drought-rules/",
  },
  {
    k: "gpm",
    name: "Hose GPM Flow",
    impact: "5.5 – 20 GPM",
    d: "Switching from a long 5/8\" hose to a 3/4\" contractor hose or dual spigots cuts multi-day fill windows almost in half.",
    href: "/garden-hose-flow-rate-and-well-water-guides/",
  },
  {
    k: "truck",
    name: "Water Tankers",
    impact: "$295 – $525/load",
    d: "A 6,500-gallon potable tanker unloads in ~45 minutes—critical for seating new vinyl liners and protecting weak private wells.",
    href: "/water-truck-delivery-vs-garden-hose/",
  },
  {
    k: "well",
    name: "Well & Metals",
    impact: "Iron / Copper",
    d: "Private wells cost only ~$0.25/1,000 gal in pump kWh, but require pump rest cycles, inline KDF pre-filters, and metal sequestrants.",
    href: "/hose-pre-filters-hoses-and-draining-pumps/",
  },
  {
    k: "evap",
    name: "Evaporation",
    impact: "1.0 – 2.4 in/wk",
    d: "Sunbelt and windy pools lose 350–900 gallons weekly to evaporation. A 12-mil solar cover eliminates up to 78% of refill loss.",
    href: "/pool-evaporation-and-refill-cost-guides/",
  },
  {
    k: "chem",
    name: "Fresh-Fill Startup",
    impact: "CYA + Salt + LSI",
    d: "Day-1 tap water needs stabilizer (CYA), alkalinity buffering, and FAS-DPD testing so sunlight and scaling don't ruin the fill.",
    href: "/fresh-fill-water-chemistry-and-startup/",
  },
  {
    k: "pump",
    name: "Pump & Season",
    impact: "$65 – $280/mo",
    d: "Variable-speed pumps slash circulation electricity by ~65% compared to old single-speed motors across 4-to-12-month swim seasons.",
    href: "/seasonal-pool-maintenance-costs/",
  },
];

export default function PoolCostOrbit() {
  const [selected, setSelected] = useState<OrbitFactor>(FACTORS[0]);

  return (
    <section className="wrap py-20">
      <div className="grid items-center gap-12 lg:grid-cols-[1fr_1.05fr]">
        <div>
          <span className="eyebrow">8 Pool Cost Drivers</span>
          <h2 className="section-title mt-3 text-pfcink">
            What Actually Drives Your Pool Fill &amp; Season Bill
          </h2>
          <p className="mt-4 text-base text-[var(--muted)]">
            Hover or click any node in the orbit to see how utility billing units, hose hydraulics, water delivery trucks, and evaporation shape your annual pool budget.
          </p>

          <div className="mt-7 rounded-3xl border border-[#06b6d4]/35 bg-gradient-to-br from-pfcsky to-white p-6 shadow-md">
            <div className="flex items-center justify-between gap-2">
              <span className="text-xs font-extrabold uppercase tracking-wider text-pfccyandeep">
                Selected Pool Cost Factor
              </span>
              <span className="rounded-full bg-[#04121d] px-3 py-0.5 text-xs font-bold text-[#67e8f9]">
                {selected.impact}
              </span>
            </div>
            <h3 className="mt-2 font-display text-2xl font-extrabold text-pfcink">
              {selected.name}
            </h3>
            <p className="mt-2 text-sm text-slate-700 leading-relaxed">
              {selected.d}
            </p>
            <Link href={selected.href} className="btn btn-primary mt-5 !px-5 !py-2.5 text-xs">
              Explore {selected.name} Guides →
            </Link>
          </div>
        </div>

        <div className="orbit mx-auto w-full max-w-[430px]">
          <div className="orbit-ring" />
          <div className="orbit-ring r2" />
          <div className="absolute inset-0 grid place-items-center">
            <div className="grid h-28 w-28 place-items-center rounded-full bg-gradient-to-br from-[#04121d] to-[#08334a] text-center text-white shadow-xl border border-[#06b6d4]/50">
              <div>
                <span className="block text-xl">💧</span>
                <span className="block font-display text-xs font-extrabold">Fill Cost</span>
                <span className="block text-[10px] text-[#67e8f9]">8 Drivers</span>
              </div>
            </div>
          </div>

          <div className="orbit-spin">
            {FACTORS.map((f, idx) => {
              const angle = (idx / FACTORS.length) * Math.PI * 2;
              const x = 50 + Math.cos(angle) * 42;
              const y = 50 + Math.sin(angle) * 42;
              const active = selected.k === f.k;
              return (
                <div
                  key={f.k}
                  className="orbit-item absolute -translate-x-1/2 -translate-y-1/2"
                  style={{ left: `${x}%`, top: `${y}%` }}
                >
                  <button
                    type="button"
                    onMouseEnter={() => setSelected(f)}
                    onClick={() => setSelected(f)}
                    className={`rounded-full px-3 py-1.5 text-xs font-bold shadow-md transition ${
                      active
                        ? "bg-[#04121d] text-[#67e8f9] ring-2 ring-[#06b6d4]"
                        : "bg-white text-pfcink border border-[var(--line)] hover:border-pfccyan"
                    }`}
                  >
                    {f.name}
                  </button>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
