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
  title: "Garden Hose vs. Water Delivery Truck Calculator | PoolFillCost.com",
  description:
    "Compare garden hose fill costs and hours against a bulk water delivery truck quote (6,500 gal loads), including hybrid 1-truck + hose strategies.",
  alternates: { canonical: `${SITE_URL}/garden-hose-vs-water-truck-calculator/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/garden-hose-vs-water-truck-calculator/`,
    title: "Garden Hose vs. Water Delivery Truck Calculator | PoolFillCost.com",
    description:
      "Side-by-side pool fill cost and speed comparison between residential garden hoses and bulk potable water tanker deliveries.",
    images: [{ url: OG_DEFAULT(), width: 1200, height: 800, alt: "Garden Hose vs. Water Truck Calculator" }],
  },
};

export default function GardenHoseVsWaterTruckCalculatorPage() {
  const products = getContextualAmazonProducts({
    productIds: [
      "pleatco-purestart-hose-prefilter",
      "jacks-magic-purple-stuff",
      "taylor-k2006c-fas-dpd-kit",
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
          name: "PoolFillCost.com Garden Hose vs. Water Truck Calculator",
          url: `${SITE_URL}/garden-hose-vs-water-truck-calculator/`,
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
                  name: "Garden Hose vs. Water Truck Calculator",
                  href: "/garden-hose-vs-water-truck-calculator/",
                },
              ]}
            />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-pfcink">
              Garden Hose vs. Water Delivery Truck Calculator
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Enter your pool volume and local bulk water tanker quote to compare municipal or private well hose fills against full tanker delivery and the hybrid 1-truck + hose strategy.
            </p>
          </div>
        </section>

        <section className="wrap py-12 space-y-10">
          <CalculatorWidget defaultTab="truck" />
          <AmazonAffiliateBox
            variant="showcase"
            sectionTitle="Essential Pre-Filters, Metal Control & Startup Test Kits"
            sectionSubtitle="Protect liners and plaster whether filling from a garden hose, private well, or bulk delivery tanker."
            products={products}
            source="calc-truck-page"
          />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
