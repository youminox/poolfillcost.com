"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";

type SearchItem = { t: string; p: string; c: string; tr?: boolean };

export default function Header({ variant = "light" }: { variant?: "dark" | "light" }) {
  const [openSearch, setOpenSearch] = useState(false);
  const [openMenu, setOpenMenu] = useState(false);
  const [q, setQ] = useState("");
  const [items, setItems] = useState<SearchItem[]>([]);
  const [scrolled, setScrolled] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setOpenSearch((v) => !v);
      } else if (e.key === "Escape") {
        setOpenSearch(false);
        setOpenMenu(false);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("keydown", onKey);
    };
  }, []);

  useEffect(() => {
    if (!openSearch) return;
    setTimeout(() => inputRef.current?.focus(), 60);
    if (items.length === 0) {
      fetch("/search-index.json")
        .then((r) => r.json())
        .then((d) => {
          if (Array.isArray(d)) setItems(d);
        })
        .catch(() => {});
    }
  }, [openSearch, items.length]);

  const terms = q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const results = terms.length
    ? items
        .filter((it) => {
          const hay = `${it.t} ${it.c} ${it.p}`.toLowerCase();
          return terms.every((t) => hay.includes(t));
        })
        .slice(0, 14)
    : items.slice(0, 10);

  const dark = variant === "dark" && !scrolled;

  return (
    <>
      <header
        className={`fixed inset-x-0 top-0 z-50 transition-all duration-300 ${
          dark
            ? "bg-[#04121d]/65 text-white backdrop-blur-md border-b border-white/10"
            : "bg-white/95 text-pfcink backdrop-blur-md border-b border-[var(--line)] shadow-sm"
        }`}
      >
        <div className="wrap flex h-[68px] items-center justify-between gap-4">
          <Link href="/" className="flex items-center gap-2.5 font-display text-lg font-extrabold tracking-tight">
            <span className="grid h-9 w-9 place-items-center rounded-xl bg-gradient-to-br from-[#06b6d4] to-[#0284c7] text-white shadow-md">
              💧
            </span>
            <span>
              PoolFill<span className="text-pfcaqua">Cost</span>
            </span>
          </Link>

          <nav className="hidden lg:flex items-center gap-5 text-sm font-semibold">
            <Link href="/pool-volume-and-fill-cost-calculator/" className="hover:text-pfcaqua transition">
              Fill Calculator
            </Link>
            <Link href="/garden-hose-vs-water-truck-calculator/" className="hover:text-pfcaqua transition">
              Hose vs. Truck
            </Link>
            <Link href="/seasonal-pool-maintenance-cost-calculator/" className="hover:text-pfcaqua transition">
              Seasonal Cost
            </Link>
            <Link href="/pool-fill-cost-by-city/" className="hover:text-pfcaqua transition">
              120 US Cities
            </Link>
            <Link href="/water-flow-meters-and-smart-monitors/" className="hover:text-pfcaqua transition">
              Flow Meters
            </Link>
            <Link href="/pool-water-test-kits-and-digital-testers/" className="hover:text-pfcaqua transition">
              Test Kits
            </Link>
          </nav>

          <div className="flex items-center gap-2.5">
            <button
              type="button"
              onClick={() => setOpenSearch(true)}
              className={`flex items-center gap-2 rounded-full px-3.5 py-1.5 text-xs font-semibold transition ${
                dark
                  ? "bg-white/10 border border-white/20 text-white hover:bg-white/20"
                  : "bg-slate-100 border border-slate-200 text-slate-700 hover:bg-slate-200/70"
              }`}
            >
              <span>Search 800+ Guides</span>
              <kbd className="hidden sm:inline rounded bg-black/15 px-1.5 py-0.5 text-[10px] font-bold">
                ⌘K
              </kbd>
            </button>
            <Link
              href="/pool-volume-and-fill-cost-calculator/"
              className="hidden sm:inline-flex btn btn-aqua !px-4 !py-2 text-xs"
            >
              Calculator
            </Link>
            <button
              type="button"
              onClick={() => setOpenMenu((v) => !v)}
              aria-label="Toggle menu"
              className="lg:hidden rounded-xl border border-current/20 p-2 text-sm font-bold"
            >
              {openMenu ? "✕" : "☰"}
            </button>
          </div>
        </div>

        {openMenu && (
          <div className="lg:hidden border-t border-[var(--line)] bg-white text-pfcink px-5 py-4 space-y-2.5 text-sm font-semibold shadow-xl">
            <Link href="/pool-volume-and-fill-cost-calculator/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Pool Volume & Fill Cost Calculator
            </Link>
            <Link href="/garden-hose-vs-water-truck-calculator/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Hose vs. Water Truck Calculator
            </Link>
            <Link href="/seasonal-pool-maintenance-cost-calculator/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Seasonal Maintenance Calculator
            </Link>
            <Link href="/pool-fill-cost-by-city/" className="block py-1" onClick={() => setOpenMenu(false)}>
              120 US Cities Water Rates
            </Link>
            <Link href="/pool-volume-and-fill-time-by-size/" className="block py-1" onClick={() => setOpenMenu(false)}>
              85 Pool Sizes & Gallons
            </Link>
            <Link href="/water-flow-meters-and-smart-monitors/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Flow Meters & Smart Monitors
            </Link>
            <Link href="/smart-hose-timers-and-auto-shutoff-valves/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Smart Hose Timers
            </Link>
            <Link href="/pool-water-test-kits-and-digital-testers/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Pool Water Test Kits
            </Link>
            <Link href="/html-sitemap/" className="block py-1" onClick={() => setOpenMenu(false)}>
              Full Sitemap
            </Link>
          </div>
        )}
      </header>

      {openSearch && (
        <div
          className="fixed inset-0 z-[70] flex items-start justify-center bg-[#04121d]/70 p-4 pt-20 backdrop-blur-sm"
          onClick={() => setOpenSearch(false)}
        >
          <div
            className="w-full max-w-2xl overflow-hidden rounded-3xl border border-[var(--line)] bg-white shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-3 border-b border-[var(--line)] px-5 py-3.5">
              <span className="text-slate-400">🔍</span>
              <input
                ref={inputRef}
                value={q}
                onChange={(e) => setQ(e.target.value)}
                placeholder="Search cities, pool sizes, water trucks, flow meters, test kits..."
                className="flex-1 bg-transparent text-sm text-pfcink outline-none"
              />
              <button
                type="button"
                onClick={() => setOpenSearch(false)}
                className="rounded-lg bg-slate-100 px-2 py-1 text-xs font-bold text-slate-600"
              >
                ESC
              </button>
            </div>
            <div className="max-h-[60vh] overflow-y-auto p-3 space-y-1">
              {results.map((r) => (
                <Link
                  key={r.p}
                  href={r.p}
                  onClick={() => setOpenSearch(false)}
                  className="flex items-center justify-between gap-3 rounded-xl px-3.5 py-2.5 text-sm hover:bg-pfcsky transition"
                >
                  <div>
                    <p className="font-bold text-pfcink">{r.t}</p>
                    <p className="text-[11px] uppercase tracking-wider text-[var(--muted)]">
                      {r.c.replace(/-/g, " ")}
                    </p>
                  </div>
                  {r.tr && (
                    <span className="shrink-0 rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-extrabold text-amber-800">
                      Amazon Gear
                    </span>
                  )}
                </Link>
              ))}
              {results.length === 0 && (
                <p className="p-6 text-center text-sm text-[var(--muted)]">
                  No matching guides found. Try a US city, pool dimensions, or Amazon gear category.
                </p>
              )}
            </div>
          </div>
        </div>
      )}
    </>
  );
}
