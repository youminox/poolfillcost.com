"use client";

import { useEffect, useRef } from "react";
import OpenChatButton from "../OpenChatButton";

function Particles() {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current;
    if (!c || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const ctx = c.getContext("2d");
    if (!ctx) return;
    let raf = 0;
    let running = false;
    let w = 0,
      h = 0;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const resize = () => {
      w = c.clientWidth;
      h = c.clientHeight;
      c.width = w * dpr;
      c.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    const COLORS = ["103,232,249", "56,189,248", "52,211,153", "6,182,212", "251,191,36"];
    const N = w < 700 ? 40 : 100;
    const ps = Array.from({ length: N }, () => ({
      x: Math.random() * w,
      y: Math.random() * h,
      r: Math.random() * 2.4 + 0.7,
      vx: (Math.random() - 0.5) * 0.25,
      vy: -Math.random() * 0.35 - 0.05,
      c: COLORS[(Math.random() * COLORS.length) | 0],
      a: Math.random() * 0.55 + 0.25,
    }));
    let mx = -999,
      my = -999;
    const onMove = (e: PointerEvent) => {
      const r = c.getBoundingClientRect();
      mx = e.clientX - r.left;
      my = e.clientY - r.top;
    };
    const tick = () => {
      ctx.clearRect(0, 0, w, h);
      for (const p of ps) {
        const dx = p.x - mx,
          dy = p.y - my,
          d2 = dx * dx + dy * dy;
        if (d2 < 16000) {
          const f = (16000 - d2) / 16000;
          p.vx += (dx / 4000) * f;
          p.vy += (dy / 4000) * f;
        }
        p.vx *= 0.975;
        p.vy = p.vy * 0.975 - 0.006;
        p.x += p.vx;
        p.y += p.vy;
        if (p.y < -10) {
          p.y = h + 10;
          p.x = Math.random() * w;
        }
        if (p.x < -10) p.x = w + 10;
        if (p.x > w + 10) p.x = -10;
        ctx.beginPath();
        ctx.fillStyle = `rgba(${p.c},${p.a})`;
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }
      raf = requestAnimationFrame(tick);
    };
    const play = () => {
      if (running) return;
      running = true;
      raf = requestAnimationFrame(tick);
    };
    const pause = () => {
      running = false;
      cancelAnimationFrame(raf);
    };
    const io = new IntersectionObserver(([e]) => (e.isIntersecting ? play() : pause()));
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const ric = (window as any).requestIdleCallback || ((f: () => void) => setTimeout(f, 300));
    ric(() => io.observe(c));
    window.addEventListener("resize", resize);
    window.addEventListener("pointermove", onMove, { passive: true });
    return () => {
      pause();
      io.disconnect();
      window.removeEventListener("resize", resize);
      window.removeEventListener("pointermove", onMove);
    };
  }, []);
  return <canvas ref={ref} className="pointer-events-none absolute inset-0 -z-[1] h-full w-full" aria-hidden />;
}

export default function Hero() {
  const card = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = card.current;
    if (!el || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    let tx = 0,
      ty = 0,
      cx = 0,
      cy = 0,
      raf = 0;
    const loop = () => {
      cx += (tx - cx) * 0.08;
      cy += (ty - cy) * 0.08;
      el.style.transform = `rotateY(${cx}deg) rotateX(${cy}deg)`;
      if (Math.abs(tx - cx) > 0.01 || Math.abs(ty - cy) > 0.01) raf = requestAnimationFrame(loop);
      else raf = 0;
    };
    const kick = () => {
      if (!raf) raf = requestAnimationFrame(loop);
    };
    const onMove = (e: PointerEvent) => {
      if (e.pointerType !== "mouse") return;
      tx = (e.clientX / window.innerWidth - 0.5) * 20;
      ty = -(e.clientY / window.innerHeight - 0.5) * 14;
      kick();
    };
    window.addEventListener("pointermove", onMove, { passive: true });
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("pointermove", onMove);
    };
  }, []);

  const words = ["Pool", "Fill", "Cost", "&", "Time"];
  return (
    <section className="hero min-h-[95svh] pt-[68px]">
      <div className="hero-aurora" />
      <div className="hero-grid" />
      <Particles />
      <div className="wrap grid min-h-[calc(95svh-68px)] items-center gap-10 py-14 lg:grid-cols-[1.12fr_1fr] lg:py-10">
        <div className="relative z-10">
          <span className="chip text-white/90">
            <span className="h-2 w-2 animate-pulse rounded-full bg-[#67e8f9]" />
            US Homeowner Pool Guide · 120 Cities · Hose vs. Water Truck Math
          </span>

          <h1 className="hero-title mt-6">
            <span className="block">
              {words.map((w, i) => (
                <span key={w}>
                  <span
                    className="hw"
                    style={{ animationDelay: `${0.06 + i * 0.09}s, ${-i * 1.1}s` }}
                  >
                    {w}
                  </span>
                  {i < words.length - 1 ? " " : ""}
                </span>
              ))}
            </span>
            <span className="mt-1 block text-white">Down to the Gallon.</span>
          </h1>

          <p className="mt-5 max-w-xl text-base sm:text-lg text-white/80 leading-relaxed">
            Built for US swimming pool owners. Estimate your exact{" "}
            <strong className="text-white">pool volume in gallons</strong>, calculate{" "}
            <strong className="text-white">hose fill time &amp; local water bills</strong>, claim{" "}
            <strong className="text-[#67e8f9]">city sewer credits</strong>, and compare{" "}
            <strong className="text-white">bulk water truck quotes</strong> before turning on the spigot.
          </p>

          <div className="mt-8 flex flex-wrap items-center gap-3.5">
            <a
              href="#calculator"
              data-magnetic
              className="btn btn-aqua shine text-sm sm:text-base"
            >
              Calculate My Pool Fill Cost →
            </a>
            <OpenChatButton className="btn btn-glass text-sm sm:text-base" />
          </div>

          <div className="mt-8 flex flex-wrap gap-6 text-xs sm:text-sm text-white/75">
            <div>
              <strong className="block font-display text-xl text-white">120</strong>
              <span>US City Water Rates</span>
            </div>
            <div>
              <strong className="block font-display text-xl text-white">85</strong>
              <span>Pool Size Presets</span>
            </div>
            <div>
              <strong className="block font-display text-xl text-white">800+</strong>
              <span>Guides &amp; Gear Reviews</span>
            </div>
          </div>
        </div>

        <div className="tilt-stage relative mx-auto w-full max-w-[480px]">
          <div ref={card} className="tilt-card relative rounded-[30px] border border-white/15 bg-[#041826]/90 p-6 sm:p-7 shadow-2xl">
            <div className="tilt-glow" />
            <div className="halo-ring" />

            <div className="price-badge -right-4 -top-6 z-20 hidden sm:grid">
              <svg viewBox="0 0 120 120" className="h-full w-full">
                <defs>
                  <path
                    id="badgeArc"
                    d="M 60,60 m -44,0 a 44,44 0 1,1 88,0 a 44,44 0 1,1 -88,0"
                  />
                </defs>
                <text fill="#032230" fontSize="9.2" fontWeight="800" letterSpacing="2.2">
                  <textPath href="#badgeArc">
                    GALLONS • HOSE GPM • TRUCK QUOTE • SEWER CREDIT •
                  </textPath>
                </text>
              </svg>
              <div className="leading-tight">
                <span className="block font-display text-xl font-extrabold">17.2k</span>
                <span className="block text-[9px] font-extrabold uppercase tracking-wider">
                  Avg Gal
                </span>
              </div>
            </div>

            <div className="relative z-10">
              <p className="text-[11px] font-bold uppercase tracking-[0.15em] text-[#67e8f9]">
                Live Benchmark · 16x32 ft Inground Pool (17,235 Gal)
              </p>
              <h2 className="mt-1.5 font-display text-2xl font-extrabold text-white">
                Garden Hose vs. Water Truck
              </h2>

              <div className="mt-5 space-y-3">
                {[
                  {
                    label: "Municipal Water w/ Sewer Credit (~$6/1k)",
                    val: "$103",
                    sub: "33.8 hrs @ 8.5 GPM",
                    pct: "20%",
                    bar: "bg-[#34d399]",
                  },
                  {
                    label: "Water + Sewer Uncredited (~$14/1k)",
                    val: "$241",
                    sub: "19.8 hrs @ 14.5 GPM (3/4\" hose)",
                    pct: "45%",
                    bar: "bg-[#38bdf8]",
                  },
                  {
                    label: "Bulk Water Truck (3 x 6,500-Gal Loads)",
                    val: "$1,155",
                    sub: "~2.3 hrs total unload",
                    pct: "92%",
                    bar: "bg-[#fbbf24]",
                  },
                ].map((row) => (
                  <div key={row.label} className="rounded-xl bg-white/5 p-3 border border-white/10">
                    <div className="flex items-center justify-between text-xs font-semibold text-white/90">
                      <span>{row.label}</span>
                      <span className="font-bold text-white">{row.val}</span>
                    </div>
                    <div className="mt-2 h-2 w-full overflow-hidden rounded-full bg-white/10">
                      <div className={`h-full rounded-full ${row.bar}`} style={{ width: row.pct }} />
                    </div>
                    <p className="mt-1 text-[10px] text-white/60 text-right">{row.sub}</p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
