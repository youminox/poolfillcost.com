import Link from "next/link";
import {
  AFFILIATE_DISCLOSURE,
  LEGAL_EMAIL,
  LEGAL_LOCATION,
  LEGAL_OWNER,
  getCategories,
} from "@/lib/content";

export default function Footer() {
  const cats = getCategories();
  return (
    <footer className="bg-[#04121d] text-white/80 pt-16 pb-12 border-t border-white/10">
      <div className="wrap grid gap-10 md:grid-cols-2 lg:grid-cols-4">
        <div>
          <Link href="/" className="inline-flex items-center gap-2 font-display text-xl font-extrabold text-white">
            <span className="grid h-8 w-8 place-items-center rounded-lg bg-gradient-to-br from-[#06b6d4] to-[#0284c7] text-sm">
              💧
            </span>
            <span>
              PoolFill<span className="text-[#67e8f9]">Cost</span>.com
            </span>
          </Link>
          <p className="mt-3 text-sm leading-relaxed text-white/65">
            Independent US swimming pool volume, municipal water &amp; sewer fill cost, garden hose GPM vs. water truck, and seasonal maintenance guide.
          </p>
          <div className="mt-4 rounded-xl border border-white/10 bg-white/5 p-3.5 text-xs text-white/80 space-y-1.5">
            <p className="leading-relaxed">
              This website is owned by{" "}
              <Link
                href="/carlos-eden-lingan-borja/"
                className="font-bold text-[#67e8f9] underline decoration-[#67e8f9]/60 underline-offset-2 hover:text-white"
              >
                CARLOS EDEN LINGAN BORJA
              </Link>
              .
            </p>
            <p className="text-white/65">
              {LEGAL_LOCATION} ·{" "}
              <a href={`mailto:${LEGAL_EMAIL}`} className="text-[#67e8f9] underline hover:text-white">
                {LEGAL_EMAIL}
              </a>
            </p>
          </div>
        </div>

        <div>
          <p className="font-display text-sm font-bold uppercase tracking-wider text-white">
            Interactive Calculators
          </p>
          <ul className="mt-3 space-y-2 text-sm">
            <li>
              <Link href="/pool-volume-and-fill-cost-calculator/" className="hover:text-[#67e8f9]">
                Pool Volume &amp; Fill Cost Calculator
              </Link>
            </li>
            <li>
              <Link href="/garden-hose-vs-water-truck-calculator/" className="hover:text-[#67e8f9]">
                Garden Hose vs. Water Truck Tool
              </Link>
            </li>
            <li>
              <Link href="/seasonal-pool-maintenance-cost-calculator/" className="hover:text-[#67e8f9]">
                Seasonal Maintenance Estimator
              </Link>
            </li>
            <li>
              <Link href="/html-sitemap/" className="hover:text-[#67e8f9]">
                HTML Sitemap (820+ Pages)
              </Link>
            </li>
          </ul>
        </div>

        <div>
          <p className="font-display text-sm font-bold uppercase tracking-wider text-white">
            Guides &amp; Amazon Pool Gear
          </p>
          <ul className="mt-3 space-y-1.5 text-xs">
            {cats.map((c) => (
              <li key={c.slug}>
                <Link href={`/${c.slug}/`} className="hover:text-[#67e8f9]">
                  {c.name} ({c.targetArticles})
                </Link>
              </li>
            ))}
          </ul>
        </div>

        <div>
          <p className="font-display text-sm font-bold uppercase tracking-wider text-white">
            Policies &amp; Transparency
          </p>
          <ul className="mt-3 space-y-2 text-sm">
            <li><Link href="/about/" className="hover:text-[#67e8f9]">About Us</Link></li>
            <li><Link href="/contact/" className="hover:text-[#67e8f9]">Contact</Link></li>
            <li><Link href="/editorial-policy/" className="hover:text-[#67e8f9]">Editorial Policy</Link></li>
            <li><Link href="/affiliate-disclosure/" className="hover:text-[#67e8f9]">Affiliate Disclosure</Link></li>
            <li><Link href="/privacy-policy/" className="hover:text-[#67e8f9]">Privacy Policy</Link></li>
            <li><Link href="/cookie-policy/" className="hover:text-[#67e8f9]">Cookie Policy</Link></li>
            <li><Link href="/terms-of-use/" className="hover:text-[#67e8f9]">Terms of Use</Link></li>
          </ul>
        </div>
      </div>

      <div className="wrap mt-10 border-t border-white/10 pt-6 text-xs text-white/55 space-y-2">
        <p>{AFFILIATE_DISCLOSURE}</p>
        <p>
          © {new Date().getFullYear()} PoolFillCost.com ({LEGAL_LOCATION}) · {LEGAL_EMAIL}. All water cost, fill time, and chemical benchmarks are informational estimates.
        </p>
      </div>
    </footer>
  );
}
