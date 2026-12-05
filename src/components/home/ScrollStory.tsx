"use client";

import { useEffect, useRef, useState } from "react";

const STEPS = [
  {
    n: "01",
    tag: "Volume & Pre-Filter",
    title: "Calculate Exact Gallons & Attach an Iron Pre-Filter",
    desc: "Measure length, width, and average depth before starting. On private wells or older copper pipes, a $35 inline KDF pre-filter traps dissolved iron before chlorine can stain your liner or plaster.",
    metric: "7.48 Gal / ft³",
  },
  {
    n: "02",
    tag: "Meter & Auto-Shutoff",
    title: "Log Every Gallon With a Brass Flow Meter & Smart Timer",
    desc: "Upgrading to a 3/4-inch hose jumps flow from ~8.5 GPM to ~14.5 GPM—cutting 14+ hours off a 17,000-gallon fill—while a flow meter plus smart shutoff prevents costly overnight yard floods.",
    metric: "-41% Fill Time",
  },
  {
    n: "03",
    tag: "Sewer Credit Savings",
    title: "Submit Your Flow Reading for a City Sewer Rebate",
    desc: "Over 65% of major US cities offer an annual pool-fill sewer credit or winter-quarter averaging cap. Photo-logging your brass flow meter typically trims 45%–65% off the combined utility bill.",
    metric: "Save $90–$290",
  },
  {
    n: "04",
    tag: "Day-1 Startup Balance",
    title: "Lock Metals, Add Stabilizer (CYA) & Test With FAS-DPD",
    desc: "Fresh tap water has 0 ppm CYA stabilizer, meaning summer UV burns off 80% of unstabilized chlorine in hours. Test tap TA and calcium first, add CYA in a sock, and verify with a Taylor drop kit.",
    metric: "30–50 ppm CYA",
  },
];

export default function ScrollStory() {
  const wrapRef = useRef<HTMLDivElement>(null);
  const [active, setActive] = useState(0);

  useEffect(() => {
    let ctx: { revert: () => void } | undefined;
    (async () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      const gsap = (await import("gsap")).default;
      const { ScrollTrigger } = await import("gsap/ScrollTrigger");
      gsap.registerPlugin(ScrollTrigger);
      if (!wrapRef.current) return;
      ctx = gsap.context(() => {
        ScrollTrigger.create({
          trigger: wrapRef.current,
          start: "top 18%",
          end: "bottom 75%",
          onUpdate: (self) => {
            const idx = Math.min(STEPS.length - 1, Math.floor(self.progress * STEPS.length));
            setActive(idx);
          },
        });
      }, wrapRef);
    })();
    return () => ctx?.revert();
  }, []);

  return (
    <section ref={wrapRef} className="wrap py-20">
      <div className="grid gap-10 lg:grid-cols-[0.95fr_1.05fr] lg:items-start">
        <div className="lg:sticky lg:top-28 rounded-3xl bg-gradient-to-br from-[#04121d] via-[#06283d] to-[#063847] p-7 sm:p-9 text-white shadow-2xl">
          <span className="eyebrow !text-[#67e8f9]">Empty Pool to Balanced Swim</span>
          <h2 className="mt-3 font-display text-3xl sm:text-4xl font-extrabold leading-tight">
            4 Steps That Cut Pool Fill Costs &amp; Startup Headaches
          </h2>
          <p className="mt-3 text-sm text-white/75 leading-relaxed">
            Whether you are opening an inground gunite pool, settling a new vinyl liner, or filling a 24-ft above-ground pool, following these four steps saves water, money, and chemicals.
          </p>

          <div className="mt-7 rounded-2xl border border-white/15 bg-white/5 p-5">
            <div className="flex items-center justify-between text-xs font-bold uppercase tracking-wider text-[#67e8f9]">
              <span>Step {STEPS[active].n} · {STEPS[active].tag}</span>
              <span>{STEPS[active].metric}</span>
            </div>
            <h3 className="mt-2 font-display text-xl font-extrabold text-white">
              {STEPS[active].title}
            </h3>
            <p className="mt-2 text-sm text-white/80 leading-relaxed">
              {STEPS[active].desc}
            </p>
            <div className="mt-4 flex gap-1.5">
              {STEPS.map((s, idx) => (
                <button
                  key={s.n}
                  type="button"
                  onClick={() => setActive(idx)}
                  aria-label={`Select step ${s.n}`}
                  className={`h-2 flex-1 rounded-full transition ${
                    idx === active ? "bg-[#67e8f9]" : "bg-white/20 hover:bg-white/35"
                  }`}
                />
              ))}
            </div>
          </div>
        </div>

        <div className="space-y-4">
          {STEPS.map((s, idx) => (
            <button
              key={s.n}
              type="button"
              onClick={() => setActive(idx)}
              className={`spot w-full text-left rounded-2xl border p-6 transition ${
                idx === active
                  ? "border-[#06b6d4] bg-[#eef8fd] shadow-lg"
                  : "border-[var(--line)] bg-white hover:border-sky-300"
              }`}
            >
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-extrabold uppercase tracking-wider text-pfccyandeep">
                  {s.n} · {s.tag}
                </span>
                <span className="rounded-full bg-[#04121d] px-2.5 py-0.5 text-[11px] font-bold text-[#67e8f9]">
                  {s.metric}
                </span>
              </div>
              <h3 className="mt-2 font-display text-lg font-extrabold text-pfcink">
                {s.title}
              </h3>
              <p className="mt-1.5 text-sm text-[var(--muted)] leading-relaxed">
                {s.desc}
              </p>
            </button>
          ))}
        </div>
      </div>
    </section>
  );
}
