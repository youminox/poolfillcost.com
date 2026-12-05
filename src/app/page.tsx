import type { Metadata } from "next";
import Link from "next/link";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import ReadingProgress from "@/components/ReadingProgress";
import SplitHeading from "@/components/SplitHeading";
import ClientEffects from "@/components/ClientEffects";
import CalculatorWidget from "@/components/CalculatorWidget";
import OpenChatButton from "@/components/OpenChatButton";
import { JsonLd } from "@/components/Breadcrumbs";
import Hero from "@/components/home/Hero";
import ScrollStory from "@/components/home/ScrollStory";
import HoseHydraulicsFlow from "@/components/home/HoseHydraulicsFlow";
import PoolCostOrbit from "@/components/home/PoolCostOrbit";
import PoolBenchmarksCounters from "@/components/home/PoolBenchmarksCounters";
import HoseVsTruckSlider from "@/components/home/HoseVsTruckSlider";
import HomeownerScenariosCarousel, {
  type ScenarioCard,
} from "@/components/home/HomeownerScenariosCarousel";
import EssentialPoolGearBlock from "@/components/home/EssentialPoolGearBlock";
import CityAndSizeExplorer from "@/components/home/CityAndSizeExplorer";
import {
  LEGAL_LOCATION,
  LEGAL_OWNER,
  OG_DEFAULT,
  SITE_URL,
  ambient,
  getCategories,
  safeHref,
} from "@/lib/content";

export const metadata: Metadata = {
  title:
    "PoolFillCost.com | US Pool Volume, Water Fill Cost & Water Truck Calculator",
  description:
    "Calculate swimming pool volume in gallons, municipal water & sewer fill costs across 120 US cities, garden hose GPM fill time, water delivery truck quotes, and seasonal upkeep.",
  alternates: { canonical: `${SITE_URL}/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/`,
    title: "PoolFillCost.com — US Pool Fill Cost, Gallons & Maintenance Calculator",
    description:
      "Interactive pool volume & fill cost calculator, hose vs. water truck comparator, seasonal upkeep planner, and 800+ US pool fill guides.",
    images: [
      {
        url: OG_DEFAULT(),
        width: 1200,
        height: 800,
        alt: "PoolFillCost.com — US Swimming Pool Volume & Fill Cost Guide",
      },
    ],
  },
};

const MARQUEE_1 = [
  "16x32 Pool · ~17,235 Gallons",
  "24ft Round Pool · ~13,500 Gallons",
  "1 CCF = 748 US Gallons",
  "5/8\" Hose ≈ 8.5 GPM",
  "3/4\" Contractor Hose ≈ 14.5 GPM",
  "Bulk Water Truck ≈ 6,500 Gallons",
  "Municipal Pool Sewer Credit (-50%)",
  "12-Mil Solar Cover (-78% Evap)",
];

const MARQUEE_2 = [
  "Brass Hose Flow Meters",
  "Wi-Fi Auto-Shutoff Timers",
  "Taylor K-2006C FAS-DPD Kits",
  "Iron-Removing Hose Pre-Filters",
  "Heavy-Duty 3/4\" Hoses",
  "Submersible Cover & Drain Pumps",
  "Metal Sequestering Agents",
  "Automatic Skimmer Levelers",
];

const FAQ = [
  {
    q: "How much does it cost to fill a swimming pool with a garden hose in the US?",
    a: "Most US homeowners spend between $95 and $320 to fill a 15,000-to-20,000-gallon inground pool from a municipal tap, depending on whether wastewater sewer charges apply. Claiming an annual pool-fill sewer credit from your local water utility typically cuts the combined bill by 45% to 65%.",
  },
  {
    q: "How long does it take to fill a 15,000-gallon pool with a garden hose?",
    a: "At a typical 5/8-inch garden hose flow rate of 8.5 GPM, filling 15,000 gallons takes roughly 29.4 hours. Upgrading to a 3/4-inch high-flow contractor hose (~14.5 GPM) drops that time to about 17.2 hours, while running two outdoor spigots simultaneously (~20 GPM) finishes in around 12.5 hours.",
  },
  {
    q: "When is hiring a bulk water delivery truck better than using a garden hose?",
    a: "A 6,500-gallon water truck ($295–$525 per load) makes strong sense if you are seating a brand-new vinyl liner (where fast weight prevents wrinkles), filling from a low-yield or iron-heavy private well, or facing strict municipal drought tiers where Tier-4 rates rival delivery costs.",
  },
  {
    q: "How do I qualify for a city utility pool-fill sewer credit?",
    a: "Call or file online with your municipal water utility before turning on the hose, note your curb water meter reading before and after filling, and attach a digital brass hose flow meter between your spigot and hose so you have timestamped gallon proof.",
  },
  {
    q: "What gear should I attach to my garden hose before filling a pool?",
    a: "Start with a brass vacuum breaker (anti-siphon backflow preventer), an inline brass flow meter to track exact gallons, an iron/sediment hose pre-filter if using well or older municipal pipes, and a smart shutoff timer so multi-hour fills never overflow.",
  },
];

export default function HomePage() {
  const cats = getCategories();

  const scenarios: ScenarioCard[] = [
    {
      img: ambient("home-spring-opening"),
      t: "Spring Pool Opening & Top-Off",
      d: "Measure winter water drop, claim municipal sewer adjustments, and rebalance Day-1 chemistry cleanly.",
      href: "/seasonal-pool-maintenance-costs/spring-pool-opening-cost-chemicals-water-and-labor/",
      alt: "Sunlit backyard swimming pool during spring opening preparation",
    },
    {
      img: ambient("home-hose-flowmeter"),
      t: "Hose GPM & Flow Meter Proof",
      d: "Log exact gallons filled with a brass meter and shave 12+ hours off fills with a 3/4-inch hose.",
      href: "/water-flow-meters-and-smart-monitors/",
      alt: "Brass garden hose water flow meter attached to outdoor spigot",
    },
    {
      img: ambient("home-water-truck"),
      t: "Water Truck vs. Dual Hoses",
      d: "Know the exact break-even quote for 6,500-gallon tankers, vinyl liner seating, and hybrid fills.",
      href: "/water-truck-delivery-vs-garden-hose/",
      alt: "Residential swimming pool being filled rapidly for liner installation",
    },
    {
      img: ambient("home-well-prefilter"),
      t: "Private Well & Iron Protection",
      d: "Cycle your well pump safely and trap dissolved iron/copper before chlorination turns water brown.",
      href: "/garden-hose-flow-rate-and-well-water-guides/how-to-fill-a-pool-from-a-private-well-safely/",
      alt: "Garden hose pre-filter connected cleanly at a residential exterior faucet",
    },
    {
      img: ambient("home-solar-cover"),
      t: "Desert & Sunbelt Evaporation",
      d: "Stop losing 500+ gallons every week in Phoenix, Las Vegas, or Texas with a 12-mil solar blanket.",
      href: "/pool-evaporation-and-refill-cost-guides/",
      alt: "Clear residential pool with solar thermal cover reducing water evaporation",
    },
    {
      img: ambient("home-test-kit"),
      t: "Fresh-Fill Startup Chemistry",
      d: "Get exact stabilizer (CYA), salt bag counts, and FAS-DPD drop-kit targets from Day 1.",
      href: "/fresh-fill-water-chemistry-and-startup/",
      alt: "Pool water testing kit next to crystal clear backyard swimming pool",
    },
  ];

  return (
    <>
      <ReadingProgress />
      <Header variant="dark" />
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "WebPage",
              "@id": `${SITE_URL}/#webpage`,
              url: `${SITE_URL}/`,
              name: "PoolFillCost.com — US Swimming Pool Volume & Fill Cost Calculator",
              inLanguage: "en-US",
              isPartOf: { "@id": `${SITE_URL}/#website` },
              primaryImageOfPage: `${SITE_URL}${OG_DEFAULT()}`,
            },
            {
              "@type": "FAQPage",
              "@id": `${SITE_URL}/#faq`,
              mainEntity: FAQ.map((f) => ({
                "@type": "Question",
                name: f.q,
                acceptedAnswer: { "@type": "Answer", text: f.a },
              })),
            },
          ],
        }}
      />

      <main>
        {/* 1-2. Hero 3D + Particles */}
        <Hero />

        {/* 3. Dual Infinite Marquee */}
        <div className="relative border-b border-[var(--line)] bg-white py-5">
          <div className="marquee">
            {[0, 1].map((k) => (
              <div
                key={k}
                className="marquee-track font-display text-base sm:text-lg font-bold text-pfcink/80"
                aria-hidden={k === 1}
              >
                {MARQUEE_1.map((t) => (
                  <span key={t} className="flex items-center gap-3 whitespace-nowrap">
                    <span className="h-2.5 w-2.5 rotate-45 rounded-[2px] bg-gradient-to-br from-[#06b6d4] to-[#10b981]" />
                    {t}
                  </span>
                ))}
              </div>
            ))}
          </div>
          <div className="marquee reverse mt-3" aria-hidden>
            {[0, 1].map((k) => (
              <div
                key={k}
                className="marquee-track text-xs sm:text-sm font-semibold uppercase tracking-[0.14em] text-pfccyandeep/80"
              >
                {MARQUEE_2.map((t) => (
                  <span key={t} className="flex items-center gap-3 whitespace-nowrap">
                    <span className="h-1.5 w-1.5 rounded-full bg-pfcaqua" />
                    {t}
                  </span>
                ))}
              </div>
            ))}
          </div>
        </div>

        {/* 4. Interactive 3-in-1 Calculator Suite */}
        <section id="calculator" className="wrap py-20">
          <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
            <div>
              <span className="eyebrow">Interactive 3-in-1 Pool Calculator</span>
              <SplitHeading
                text="Calculate Gallons, Fill Cost,"
                accent={{ text: "Water Truck & Seasonal Upkeep", className: "text-pfccyan" }}
                className="section-title mt-3"
              />
            </div>
            <div className="flex flex-wrap gap-2">
              <Link href="/garden-hose-vs-water-truck-calculator/" className="btn btn-ghost !px-4 !py-2 text-xs">
                Hose vs. Truck Tool
              </Link>
              <Link href="/seasonal-pool-maintenance-cost-calculator/" className="btn btn-ghost !px-4 !py-2 text-xs">
                Seasonal Budget Tool
              </Link>
            </div>
          </div>

          <CalculatorWidget defaultTab="fill" />
        </section>

        {/* 5. Spotlight 4-Card Editorial Mosaic */}
        <section className="bg-pfcsky/55 py-20 border-y border-[var(--line)]">
          <div className="wrap grid items-center gap-10 lg:grid-cols-[0.95fr_1.05fr]">
            <div>
              <span className="eyebrow">Real US Utility Billing Math</span>
              <SplitHeading
                text="Why Every Pool Fill Bill Differs by"
                accent={{ text: "City, Hose & Sewer Credit", className: "text-pfccyan" }}
                className="section-title mt-3"
              />
              <p className="mt-4 text-base text-[var(--muted)] leading-relaxed">
                Generic calculators multiply length by width and stop there. PoolFillCost.com models real municipal billing units (<strong className="text-pfcink">CCF vs. 1,000 gallons</strong>), wastewater sewer credits, <strong className="text-pfcink">garden hose GPM friction</strong>, and <strong className="text-pfcink">6,500-gallon tanker delivery quotes</strong>.
              </p>
              <div className="mt-6 flex flex-wrap gap-3">
                <Link href="/utility-sewer-credits-and-drought-rules/" className="btn btn-primary !px-5 !py-2.5 text-xs">
                  Sewer Credit Rules →
                </Link>
                <Link href="/fresh-fill-water-chemistry-and-startup/" className="btn btn-ghost !px-5 !py-2.5 text-xs">
                  Day-1 Startup Chemistry
                </Link>
              </div>
            </div>

            <div className="grid gap-4 sm:grid-cols-2">
              {[
                {
                  icon: "📏",
                  t: "Exact Pool Geometry",
                  d: "Rectangular, round, oval, kidney, L-shape & plunge multipliers using 7.48052 gal/ft³.",
                  href: "/pool-volume-and-fill-time-by-size/",
                },
                {
                  icon: "🏛️",
                  t: "Sewer Rebate Proof",
                  d: "Many US cities charge $8–$17/1k gal for sewer—unless you log hose gallons for a credit.",
                  href: "/utility-sewer-credits-and-drought-rules/how-to-apply-for-a-pool-fill-sewer-credit-in-us-cities/",
                },
                {
                  icon: "🚛",
                  t: "Tanker Break-Even",
                  d: "Compare full water trucks vs. the smart 1-load hybrid fill for vinyl & well pools.",
                  href: "/water-truck-delivery-vs-garden-hose/",
                },
                {
                  icon: "⏱️",
                  t: "Amazon Fill Hardware",
                  d: "Brass flow meters, Wi-Fi shutoff timers, iron pre-filters & FAS-DPD test kits.",
                  href: "/water-flow-meters-and-smart-monitors/",
                },
              ].map((m) => (
                <Link key={m.t} href={m.href} className="card spot p-5">
                  <span className="text-2xl">{m.icon}</span>
                  <h3 className="mt-2 font-display text-lg font-extrabold text-pfcink">
                    {m.t}
                  </h3>
                  <p className="mt-1.5 text-xs text-[var(--muted)] leading-relaxed">
                    {m.d}
                  </p>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* 6. GSAP ScrollStory */}
        <ScrollStory />

        {/* 7. Dark Animated Hydraulics SVG */}
        <HoseHydraulicsFlow />

        {/* 8. Interactive 8-Node Orbit */}
        <PoolCostOrbit />

        {/* 9. Animated Counters */}
        <PoolBenchmarksCounters />

        {/* 10. Draggable Hose vs. Water Truck Slider */}
        <HoseVsTruckSlider />

        {/* 11. Scenarios Carousel */}
        <HomeownerScenariosCarousel items={scenarios} />

        {/* 12. Essential Amazon Pool Gear Selector */}
        <EssentialPoolGearBlock />

        {/* 13. Interactive City & Pool Size Directory */}
        <CityAndSizeExplorer />

        {/* 14. Bento Grid of All 13 Topic Silos */}
        <section className="bg-pfcsky/55 py-20 border-y border-[var(--line)]">
          <div className="wrap">
            <div className="flex flex-wrap items-end justify-between gap-4">
              <div>
                <span className="eyebrow">13 Topic Silos · 813 Guides</span>
                <h2 className="section-title mt-3 text-pfcink">
                  Complete US Pool Fill &amp; Amazon Gear Library
                </h2>
              </div>
              <Link href="/html-sitemap/" className="btn btn-primary !px-5 !py-2.5 text-xs">
                View Full Sitemap →
              </Link>
            </div>

            <div className="mt-8 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
              {cats.map((c) => (
                <Link
                  key={c.slug}
                  href={safeHref(`/${c.slug}/`)}
                  className="card spot flex flex-col justify-between p-6"
                >
                  <div>
                    <div className="flex items-center justify-between gap-2">
                      <span
                        className={`rounded-full px-2.5 py-0.5 text-[10px] font-extrabold uppercase ${
                          c.isTransactional
                            ? "bg-amber-200 text-amber-950"
                            : "bg-pfcsky text-pfccyandeep"
                        }`}
                      >
                        {c.isTransactional ? "Amazon Gear Hub" : "Cost & SEO Hub"}
                      </span>
                      <span className="text-xs font-extrabold text-slate-400">
                        {c.targetArticles} guides
                      </span>
                    </div>
                    <h3 className="mt-3 font-display text-xl font-extrabold text-pfcink">
                      {c.icon} {c.name}
                    </h3>
                    <p className="mt-2 text-xs text-[var(--muted)] leading-relaxed">
                      {c.description}
                    </p>
                  </div>
                  <span className="mt-4 text-xs font-extrabold text-pfccyandeep">
                    Explore hub →
                  </span>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* 15. Editorial Transparency + FAQs + Panoramic Final Aurora CTA */}
        <section className="wrap py-20">
          <div className="grid gap-12 lg:grid-cols-[1.15fr_0.85fr] lg:items-start">
            <div>
              <span className="eyebrow">Common Questions</span>
              <h2 className="section-title mt-3 text-pfcink">
                US Pool Fill &amp; Maintenance FAQ
              </h2>
              <div className="mt-7 space-y-3">
                {FAQ.map((f) => (
                  <details
                    key={f.q}
                    className="group rounded-2xl border border-[var(--line)] bg-white p-5 open:border-[#06b6d4]/50 open:shadow-sm"
                  >
                    <summary className="cursor-pointer list-none font-display text-base font-bold text-pfcink flex items-center justify-between gap-3">
                      <span>{f.q}</span>
                      <span className="text-pfccyan group-open:rotate-45 transition text-xl">+</span>
                    </summary>
                    <p className="mt-3 text-sm leading-relaxed text-[var(--muted)]">{f.a}</p>
                  </details>
                ))}
              </div>
            </div>

            <div className="rounded-3xl border border-[var(--line)] bg-gradient-to-br from-white to-pfcsky p-7 shadow-sm">
              <span className="eyebrow">Editorial Rigor</span>
              <h3 className="mt-3 font-display text-2xl font-extrabold text-pfcink">
                Transparent Math, Real US Rates
              </h3>
              <p className="mt-3 text-sm text-[var(--muted)] leading-relaxed">
                PoolFillCost.com is published independently by <strong className="text-pfcink">{LEGAL_OWNER}</strong> ({LEGAL_LOCATION}). Every guide separates verified water-utility math from guesswork and clearly discloses Amazon Associates hardware links (<code className="text-xs">poolfillcost.com-20</code>).
              </p>
              <div className="mt-5 space-y-2 text-xs text-slate-700">
                <p>✓ 7.48052 gal/ft³ &amp; 748-gal CCF utility conversions</p>
                <p>✓ Explicit private well pump duty/rest protection</p>
                <p>✓ Zero fabricated Amazon prices or fake star ratings</p>
              </div>
              <div className="mt-6 flex flex-wrap gap-3">
                <Link href="/about/" className="btn btn-primary !px-5 !py-2.5 text-xs">
                  About the Publisher
                </Link>
                <Link href="/affiliate-disclosure/" className="btn btn-ghost !px-5 !py-2.5 text-xs">
                  Affiliate Disclosure
                </Link>
              </div>
            </div>
          </div>

          {/* Panoramic Aurora Final CTA */}
          <div className="hero relative mt-20 rounded-[34px] p-8 sm:p-14 shadow-2xl">
            <div className="hero-aurora" />
            <div className="hero-grid" />
            <div className="relative z-10 max-w-2xl">
              <span className="chip text-white/90">Ready to Turn On the Spigot?</span>
              <h2 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold leading-tight text-white">
                Know Your Exact Pool Gallons, Bill &amp; Gear Before You Fill.
              </h2>
              <p className="mt-4 text-base text-white/80">
                Run your pool shape and city rate through our 3-in-1 calculator or ask our AI Pool Fill Advisor for a custom breakdown.
              </p>
              <div className="mt-7 flex flex-wrap gap-3.5">
                <a href="#calculator" data-magnetic className="btn btn-aqua shine text-sm">
                  Open Pool Calculator →
                </a>
                <OpenChatButton className="btn btn-glass text-sm" />
              </div>
            </div>
          </div>
        </section>
      </main>

      <Footer />
      <ClientEffects />
    </>
  );
}
