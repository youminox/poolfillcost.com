import type { Metadata } from "next";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs, { JsonLd } from "@/components/Breadcrumbs";
import CalculatorWidget from "@/components/CalculatorWidget";
import AmazonAffiliateBox from "@/components/AmazonAffiliateBox";
import ClientEffects from "@/components/ClientEffects";
import { getContextualAmazonProducts } from "@/lib/amazon";
import { SITE_URL, OG_DEFAULT } from "@/lib/content";

export const metadata: Metadata = {
  title: "Seasonal Pool Maintenance & Evaporation Cost Calculator | PoolFillCost.com",
  description:
    "Estimate your monthly and seasonal pool maintenance costs including evaporation water refills, variable-speed vs. single-speed pump kWh, chlorine vs. salt, and solar cover savings.",
  alternates: { canonical: `${SITE_URL}/seasonal-pool-maintenance-cost-calculator/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/seasonal-pool-maintenance-cost-calculator/`,
    title: "Seasonal Pool Maintenance Cost Calculator | PoolFillCost.com",
    description:
      "Calculate US seasonal swimming pool operating costs across water refills, pump electricity, sanitizer, and solar cover savings.",
    images: [{ url: OG_DEFAULT(), width: 1200, height: 800, alt: "Seasonal Pool Maintenance Calculator" }],
  },
};

export default function SeasonalPoolMaintenanceCalculatorPage() {
  const products = getContextualAmazonProducts({
    productIds: [
      "sun2solar-12mil-rect-16x32",
      "taylor-k2006c-fas-dpd-kit",
      "pool-sentry-m3000-leveler",
    ],
    count: 3,
  });

  return (
    <>
      <Header />
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "WebApplication",
          name: "PoolFillCost.com Seasonal Pool Maintenance Calculator",
          url: `${SITE_URL}/seasonal-pool-maintenance-cost-calculator/`,
          applicationCategory: "UtilitiesApplication",
          operatingSystem: "All",
        }}
      />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-pfcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs
              items={[
                {
                  name: "Seasonal Pool Maintenance Calculator",
                  href: "/seasonal-pool-maintenance-cost-calculator/",
                },
              ]}
            />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-pfcink">
              Seasonal Pool Maintenance &amp; Evaporation Calculator
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Model weekly evaporation water loss in your US climate zone, solar cover savings, pump electricity (variable-speed vs. single-speed), and DIY vs. pro service budgets.
            </p>
          </div>
        </section>

        <section className="wrap py-12 space-y-10">
          <CalculatorWidget defaultTab="maintenance" />
          <AmazonAffiliateBox
            variant="showcase"
            sectionTitle="Top Evaporation-Saving & Water-Testing Gear on Amazon"
            sectionSubtitle="Cut summer refill bills by up to 78% with 12-mil solar blankets and keep sanitizer balanced with FAS-DPD kits."
            products={products}
            source="calc-maint-page"
          />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
