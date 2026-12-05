"use client";

import { useEffect, useRef, useState } from "react";

const STATS = [
  { v: 7.48, dec: 2, prefix: "", suffix: "", label: "Gallons Per Cubic Ft", sub: "Exact US liquid constant" },
  { v: 748, dec: 0, prefix: "", suffix: " gal", label: "1 CCF Billing Unit", sub: "100 cubic feet on bills" },
  { v: 120, dec: 0, prefix: "", suffix: "", label: "US Cities Indexed", sub: "Water, sewer & credits" },
  { v: 85, dec: 0, prefix: "", suffix: "", label: "Standard Pool Sizes", sub: "Frame, vinyl & gunite" },
  { v: 78, dec: 0, prefix: "", suffix: "%", label: "Evaporation Saved", sub: "With 12-mil solar cover" },
  { v: 813, dec: 0, prefix: "", suffix: "", label: "Guides & Gear Pages", sub: "Zero-fluff US pool math" },
];

export default function PoolBenchmarksCounters() {
  const ref = useRef<HTMLDivElement>(null);
  const [prog, setProg] = useState(0);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    let started = false;
    const io = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting && !started) {
          started = true;
          const t0 = performance.now();
          const tick = (now: number) => {
            const p = Math.min(1, (now - t0) / 1100);
            setProg(1 - Math.pow(1 - p, 3));
            if (p < 1) requestAnimationFrame(tick);
          };
          requestAnimationFrame(tick);
          io.disconnect();
        }
      },
      { threshold: 0.25 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <section ref={ref} className="bg-gradient-to-r from-[#04121d] via-[#062a3d] to-[#05343f] py-16 text-white">
      <div className="wrap">
        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-6">
          {STATS.map((s) => (
            <div key={s.label} className="spot spot-dark rounded-2xl border border-white/10 bg-white/5 p-5">
              <p className="font-display text-3xl font-extrabold text-[#67e8f9]">
                {s.prefix}
                {(s.v * prog).toFixed(s.dec)}
                {s.suffix}
              </p>
              <p className="mt-1.5 text-sm font-bold text-white">{s.label}</p>
              <p className="mt-0.5 text-[11px] text-white/60">{s.sub}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
