"use client";

import { useState } from "react";
import { getProductsByIds } from "@/lib/amazon";
import AmazonAffiliateBox from "../AmazonAffiliateBox";

const TABS = [
  {
    key: "meters",
    label: "Flow Meters & Monitors",
    title: "Brass & Wi-Fi Hose Flow Meters for Exact Gallons & Sewer Credits",
    ids: [
      "restmo-brass-water-flow-meter",
      "restmo-wifi-smart-water-meter",
      "flume-2-smart-water-monitor",
    ],
  },
  {
    key: "timers",
    label: "Smart Hose Timers",
    title: "Wi-Fi Auto-Shutoff Timers & Pool Levelers That Prevent Overflows",
    ids: [
      "orbit-bhyve-xd-smart-timer",
      "linktap-g2s-wireless-timer",
      "pool-sentry-m3000-leveler",
    ],
  },
  {
    key: "testers",
    label: "Water Test Kits",
    title: "FAS-DPD Drop Kits & Digital Photometers for Fresh-Fill Chemistry",
    ids: [
      "taylor-k2006c-fas-dpd-kit",
      "lamotte-colorq-2x-pro-7",
      "taylor-k1766-salt-test-kit",
    ],
  },
  {
    key: "prefilters",
    label: "Pre-Filters, Hoses & Pumps",
    title: "Iron-Removing Hose Filters, 3/4\" High-Flow Hoses & Drain Pumps",
    ids: [
      "pleatco-purestart-hose-prefilter",
      "flexzilla-3-4-garden-hose-50ft",
      "little-giant-apcp-1700-pump",
    ],
  },
];

export default function EssentialPoolGearBlock() {
  const [active, setActive] = useState(TABS[0].key);
  const current = TABS.find((t) => t.key === active) || TABS[0];
  const products = getProductsByIds(current.ids, 3);

  return (
    <section className="wrap py-20">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <span className="eyebrow">Amazon US &amp; ES Pool Hardware Hub</span>
          <h2 className="section-title mt-3 text-pfcink">
            Essential Flow Meters, Timers, Pre-Filters &amp; Test Kits
          </h2>
        </div>
        <div className="flex flex-wrap gap-2">
          {TABS.map((t) => (
            <button
              key={t.key}
              type="button"
              onClick={() => setActive(t.key)}
              className={`rounded-full px-4 py-2 text-xs font-bold transition ${
                active === t.key
                  ? "bg-[#04121d] text-[#67e8f9]"
                  : "bg-slate-100 text-slate-700 hover:bg-slate-200"
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>
      </div>

      <AmazonAffiliateBox
        variant="showcase"
        sectionTitle={current.title}
        sectionSubtitle="Compatible with standard US 3/4-inch GHT outdoor spigots, municipal fills, well lines, and saltwater/chlorine pools."
        products={products}
        source={`home-gear-${current.key}`}
      />
    </section>
  );
}
