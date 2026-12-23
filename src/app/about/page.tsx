import type { Metadata } from "next";
import Link from "next/link";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "About PoolFillCost.com | CARLOS EDEN LINGAN BORJA",
  description:
    "About PoolFillCost.com — US swimming pool fill cost & maintenance guide owned by CARLOS EDEN LINGAN BORJA (Lima, Peru).",
  alternates: { canonical: `${SITE_URL}/about/` },
};

export default function AboutPage() {
  return (
    <SimplePage
      title="About PoolFillCost.com"
      subtitle="Transparent US pool fill cost math, water truck comparisons, and maintenance guides"
      path="/about/"
    >
      <p>
        <strong>PoolFillCost.com</strong> is an independent English-language digital resource built for US homeowners who want reliable, transparent answers on how many gallons their swimming pool holds, what a fresh fill or seasonal refill costs on their municipal or well water system, and how garden hoses compare against bulk water delivery trucks.
      </p>
      <h2>Publisher &amp; Legal Ownership</h2>
      <p>
        PoolFillCost.com is owned, published, and operated by{" "}
        <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong>. Direct inquiries can be sent to{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>.
      </p>
      <h2>What We Build</h2>
      <ul>
        <li>
          <Link href="/pool-volume-and-fill-cost-calculator/">Pool Volume &amp; Fill Cost Calculator</Link> calibrated for 120 US cities and 85 pool sizes.
        </li>
        <li>
          <Link href="/garden-hose-vs-water-truck-calculator/">Garden Hose vs. Water Delivery Truck Comparator</Link> covering 6,500-gallon tankers and hybrid fills.
        </li>
        <li>
          <Link href="/seasonal-pool-maintenance-cost-calculator/">Seasonal Pool Maintenance Estimator</Link> factoring evaporation, solar blankets, pump electricity, and chemicals.
        </li>
        <li>Over 800 dedicated SEO guides and Amazon US hardware buying guides for flow meters, smart timers, FAS-DPD water test kits, hose pre-filters, and solar covers.</li>
      </ul>
    </SimplePage>
  );
}
