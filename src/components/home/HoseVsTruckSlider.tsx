"use client";

import { useState } from "react";

export default function HoseVsTruckSlider() {
  const [pct, setPct] = useState(50);

  return (
    <section className="wrap py-20">
      <div className="mb-8 max-w-2xl">
        <span className="eyebrow">Drag To Compare</span>
        <h2 className="section-title mt-3 text-pfcink">
          Garden Hose Fill vs. Bulk Water Delivery Truck
        </h2>
        <p className="mt-3 text-base text-[var(--muted)]">
          Slide left or right to compare filling an 18,000-gallon inground pool via municipal garden hose versus hiring 3 bulk water tanker loads (6,500 gal/load).
        </p>
      </div>

      <div className="daynight border border-[var(--line)] bg-white shadow-xl">
        <div className="relative min-h-[340px] sm:min-h-[380px] overflow-hidden">
          <div className="absolute inset-0 bg-gradient-to-br from-[#eef8fd] via-white to-[#ecfdf5] p-6 sm:p-10 flex flex-col justify-between">
            <div className="max-w-md">
              <span className="inline-block rounded-full bg-[#0284c7] px-3 py-1 text-xs font-extrabold text-white">
                Garden Hose (3/4&quot; @ 14.5 GPM · City Water)
              </span>
              <h3 className="mt-4 font-display text-3xl sm:text-4xl font-extrabold text-pfcink">
                $115 – $255
              </h3>
              <p className="mt-1 text-sm font-bold text-[#059669]">
                20.7 hours total fill time (lowest cost with sewer credit)
              </p>
              <ul className="mt-5 space-y-2 text-sm text-slate-700">
                <li>✓ Saves $850+ compared to 3 full tanker truck loads</li>
                <li>✓ Track exact gallons with a $30 brass hose flow meter</li>
                <li>✓ Add a smart shutoff timer to prevent overnight overflow</li>
              </ul>
            </div>
            <p className="text-xs font-semibold text-slate-500">
              Best for: Municipal taps with sewer credits, partial CYA dilutions &amp; seasonal refills.
            </p>
          </div>

          <div
            className="absolute inset-0 bg-gradient-to-br from-[#04121d] via-[#0b2333] to-[#2e1b0d] p-6 sm:p-10 text-white flex flex-col justify-between"
            style={{ clipPath: `inset(0 0 0 ${pct}%)` }}
          >
            <div className="ml-auto max-w-md text-right">
              <span className="inline-block rounded-full bg-amber-500 px-3 py-1 text-xs font-extrabold text-slate-950">
                Bulk Water Truck (3 Loads × 6,500 Gal)
              </span>
              <h3 className="mt-4 font-display text-3xl sm:text-4xl font-extrabold text-white">
                $975 – $1,350
              </h3>
              <p className="mt-1 text-sm font-bold text-amber-300">
                ~2.5 hours total unload (zero strain on home well pump)
              </p>
              <ul className="mt-5 space-y-2 text-sm text-white/85">
                <li>• Fills 15x faster than a standard 5/8&quot; garden hose</li>
                <li>• Essential for seating new vinyl liners in one continuous push</li>
                <li>• Protects low-yield rural private wells from burnout &amp; iron</li>
              </ul>
            </div>
            <p className="ml-auto text-right text-xs font-semibold text-white/60">
              Pro tip: Hybrid fill = 1 tanker ($385) + garden hose finishes the rest!
            </p>
          </div>

          <div
            className="pointer-events-none absolute inset-y-0 z-10 w-0.5 bg-white shadow-[0_0_12px_rgba(0,0,0,0.45)]"
            style={{ left: `${pct}%` }}
          >
            <div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 rounded-full bg-[#04121d] px-2.5 py-1 text-xs font-extrabold text-[#67e8f9] shadow-lg">
              ↔
            </div>
          </div>
        </div>

        <div className="border-t border-[var(--line)] bg-slate-50 px-6 py-4">
          <div className="flex items-center justify-between text-xs font-bold text-slate-600 mb-2">
            <span>← Garden Hose ($115–$255 · 20.7 hrs)</span>
            <span>Water Delivery Truck ($975+ · 2.5 hrs) →</span>
          </div>
          <input
            type="range"
            min={5}
            max={95}
            value={pct}
            aria-label="Compare garden hose versus water delivery truck"
            onChange={(e) => setPct(Number(e.target.value))}
          />
        </div>
      </div>
    </section>
  );
}
