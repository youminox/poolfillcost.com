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
  title: "Pool Volume & Fill Cost Calculator (US 2026) | PoolFillCost.com",
  description:
    "Calculate your pool volume in US gallons, garden hose fill hours by GPM, municipal water and sewer bills across 120 US cities, and sewer credit savings.",
  alternates: { canonical: `${SITE_URL}/pool-volume-and-fill-cost-calculator/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/pool-volume-and-fill-cost-calculator/`,
    title: "Pool Volume & Fill Cost Calculator | PoolFillCost.com",
    description:
      "Interactive swimming pool gallon, hose fill time & municipal water bill calculator for US homeowners.",
    images: [{ url: OG_DEFAULT(), width: 1200, height: 800, alt: "Pool Volume & Fill Cost Calculator" }],
  },
};

export default function PoolVolumeAndFillCostCalculatorPage() {
  const products = getContextualAmazonProducts({
    productIds: [
      "restmo-brass-water-flow-meter",
      "orbit-bhyve-xd-smart-timer",
      "flexzilla-3-4-garden-hose-50ft",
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
          name: "PoolFillCost.com Pool Volume & Fill Cost Calculator",
          url: `${SITE_URL}/pool-volume-and-fill-cost-calculator/`,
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
                  name: "Pool Volume & Fill Cost Calculator",
                  href: "/pool-volume-and-fill-cost-calculator/",
                },
              ]}
            />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-pfcink">
              Pool Volume &amp; Fill Cost Calculator
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Enter your pool shape, dimensions, and shallow/deep depths—or pick from 85 standard US pool sizes—to estimate total gallons, garden hose fill hours, municipal water &amp; sewer bills, and sewer credit savings across 120 US cities.
            </p>
          </div>
        </section>

        <section className="wrap py-12 space-y-10">
          <CalculatorWidget defaultTab="fill" />
          <AmazonAffiliateBox
            variant="showcase"
            sectionTitle="Top Amazon Gear for Tracking & Controlling Your Pool Fill"
            sectionSubtitle="Brass flow meters for city sewer credit proof, smart auto-shutoff timers, and 3/4-inch high-flow hoses."
            products={products}
            source="calc-fill-page"
          />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
