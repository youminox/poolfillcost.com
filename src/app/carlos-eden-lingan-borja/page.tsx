import type { Metadata } from "next";
import Link from "next/link";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs from "@/components/Breadcrumbs";
import ClientEffects from "@/components/ClientEffects";
import { LEGAL_LOCATION, LEGAL_OWNER, SITE_NAME, SITE_URL } from "@/lib/content";

const CANONICAL_URL = `${SITE_URL}/carlos-eden-lingan-borja/`;

export const metadata: Metadata = {
  title: `CARLOS EDEN LINGAN BORJA (Charlie Lingan) | Owner of ${SITE_NAME}`,
  description: `Official publisher identity, E-E-A-T accountability, and business profile of CARLOS EDEN LINGAN BORJA (Charlie Lingan), founder and owner of ${SITE_NAME}.`,
  alternates: { canonical: CANONICAL_URL },
  openGraph: {
    type: "profile",
    url: CANONICAL_URL,
    title: `CARLOS EDEN LINGAN BORJA (Charlie Lingan) | Owner of ${SITE_NAME}`,
    description: `Learn about CARLOS EDEN LINGAN BORJA (Charlie Lingan), the legal owner and editorial publisher behind ${SITE_NAME}.`,
  },
};

const profileSchema = {
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  url: CANONICAL_URL,
  name: `CARLOS EDEN LINGAN BORJA (Charlie Lingan) — Owner of ${SITE_NAME}`,
  inLanguage: "en-US",
  mainEntity: {
    "@type": "Person",
    name: "Carlos Eden Lingan Borja",
    alternateName: "Charlie Lingan",
    email: "info@charlielingan.com",
    url: "https://charlielingan.com",
    sameAs: ["https://charlielingan.com"],
    jobTitle: `Founder, Legal Owner & Editorial Director of ${SITE_NAME}`,
  },
};

export default function OwnerProfilePage() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(profileSchema) }}
      />
      <Header />
      <main className="pt-[68px]">
        {/* Variant 3: Sunlit Sky Top Header + 3-Pillar Compliance Strip */}
        <section className="border-b border-[var(--line)] bg-gradient-to-b from-pfcsky via-white to-white py-12 sm:py-16">
          <div className="wrap">
            <Breadcrumbs
              items={[{ name: "CARLOS EDEN LINGAN BORJA", href: "/carlos-eden-lingan-borja/" }]}
            />
            <div className="mt-5 max-w-3xl">
              <span className="eyebrow">Official Ownership &amp; E-E-A-T Disclosure</span>
              <h1 className="mt-3 font-display text-3xl font-extrabold text-pfcink sm:text-5xl">
                CARLOS EDEN LINGAN BORJA{" "}
                <span className="text-pfccyan">(Charlie Lingan)</span>
              </h1>
              <p className="mt-4 text-base leading-relaxed text-[var(--muted)] sm:text-lg">
                <strong className="text-pfcink">{SITE_NAME}</strong> is owned, operated, and
                editorially directed by{" "}
                <strong className="text-pfcink">
                  CARLOS EDEN LINGAN BORJA, better known as Charlie Lingan
                </strong>
                . This official owner page documents the legal proprietorship, editorial standards,
                and direct communication channel supporting every swimming pool volume calculator,
                municipal water tariff lookup, and fill-cost benchmark published on our platform.
              </p>
            </div>

            <div className="mt-8 grid gap-4 sm:grid-cols-3">
              <div className="rounded-2xl border border-[var(--line)] bg-white p-5 shadow-xs">
                <p className="font-display text-xs font-bold uppercase tracking-wider text-pfccyandeep">
                  Legal Proprietor
                </p>
                <p className="mt-1.5 font-display text-lg font-extrabold text-pfcink">
                  {LEGAL_OWNER}
                </p>
                <p className="mt-1 text-xs text-[var(--muted)]">
                  Domiciled in {LEGAL_LOCATION} · Founder &amp; Editorial Director
                </p>
              </div>
              <div className="rounded-2xl border border-[var(--line)] bg-white p-5 shadow-xs">
                <p className="font-display text-xs font-bold uppercase tracking-wider text-pfccyandeep">
                  Program Compliance
                </p>
                <p className="mt-1.5 font-display text-lg font-extrabold text-pfcink">
                  AdSense &amp; Amazon Associates
                </p>
                <p className="mt-1 text-xs text-[var(--muted)]">
                  Aligned with Google AdSense, Amazon Associates Operating Agreement &amp; E-E-A-T
                </p>
              </div>
              <div className="rounded-2xl border border-[var(--line)] bg-white p-5 shadow-xs">
                <p className="font-display text-xs font-bold uppercase tracking-wider text-pfccyandeep">
                  Direct Publisher Desk
                </p>
                <p className="mt-1.5 font-display text-lg font-extrabold text-pfcink">
                  <a
                    href="mailto:info@charlielingan.com"
                    className="text-pfccyandeep underline decoration-pfccyan/40 underline-offset-2 hover:text-pfcink"
                  >
                    info@charlielingan.com
                  </a>
                </p>
                <p className="mt-1 text-xs text-[var(--muted)]">
                  City tariff updates, editorial corrections &amp; commercial inquiries
                </p>
              </div>
            </div>
          </div>
        </section>

        {/* Variant 3: Ownership Governance Band */}
        <section className="wrap py-12">
          <div className="rounded-3xl border border-[var(--line)] bg-white p-6 sm:p-8">
            <span className="eyebrow">Accountability &amp; Monetization Integrity</span>
            <h2 className="mt-2 font-display text-2xl font-extrabold text-pfcink sm:text-3xl">
              Ownership &amp; Editorial Oversight Behind PoolFillCost.com Water Calculations
            </h2>
            <div className="mt-4 grid gap-6 text-[0.98rem] leading-relaxed text-[#162b38] md:grid-cols-2">
              <p>
                Every interactive gallon estimator, CCF-to-gallon municipal utility conversion, and
                garden-hose GPM comparison on {SITE_NAME} is published under the direct oversight of
                CARLOS EDEN LINGAN BORJA. Clear personal attribution ensures homeowners, utility
                reviewers, and advertising networks know exactly who stands behind our engineering
                formulas and maintenance checklists in accordance with Google E-E-A-T expectations.
              </p>
              <p>
                To keep all 120-city rate lookups and pool calculators freely accessible without
                paywalls, {SITE_NAME} participates in Google AdSense and the Amazon Associates
                Operating Agreement. Commercial monetization never influences our hydraulic math,
                sewer-credit guidance, or objective comparisons of digital flow meters, smart hose
                timers, and FAS-DPD water test kits.
              </p>
            </div>
          </div>
        </section>

        {/* Variant 3: Deep-Ocean Mid-Page Entrepreneurial Credential Showcase */}
        <section className="wrap pb-12">
          <div className="hero rounded-[28px] p-7 sm:p-10">
            <div className="hero-aurora" aria-hidden="true" />
            <div className="hero-grid" aria-hidden="true" />
            <div className="grid gap-8 lg:grid-cols-12 lg:items-center">
              <div className="lg:col-span-7">
                <span className="chip text-[#67e8f9]">
                  Entrepreneurial Trajectory &amp; Operating Credentials
                </span>
                <h2 className="mt-4 font-display text-2xl font-extrabold text-white sm:text-4xl">
                  Commercial Brands &amp; Digital Ventures Built by the PoolFillCost.com Owner
                </h2>
                <p className="mt-4 text-sm leading-relaxed text-white/80 sm:text-base">
                  Alongside publishing specialized utility calculators like {SITE_NAME}, Charlie
                  Lingan is a digital entrepreneur and brand builder with a proven operating
                  background across established commercial ventures—specifically{" "}
                  <strong className="text-white">You Minox</strong>,{" "}
                  <strong className="text-white">Venzzio</strong>, and{" "}
                  <strong className="text-white">Proflimsa</strong>. That multi-sector operational
                  discipline guides how our site structures verifiable pricing tables, realistic
                  delivery-truck budgets, and durable homeowner buying advice.
                </p>
                <p className="mt-4 text-sm leading-relaxed text-white/85 sm:text-base">
                  To inspect Charlie Lingan&apos;s broader entrepreneurial portfolio, active digital
                  properties, and verified founder biography, you can visit the{" "}
                  <a
                    href="https://charlielingan.com"
                    target="_blank"
                    rel="noopener"
                    className="font-bold text-[#67e8f9] underline decoration-[#67e8f9]/70 underline-offset-4 hover:text-white"
                  >
                    official website of Charlie Lingan
                  </a>
                  .
                </p>
              </div>

              <div className="grid gap-3.5 sm:grid-cols-3 lg:col-span-5 lg:grid-cols-1">
                <div className="glass p-4">
                  <p className="font-display text-base font-extrabold text-white">You Minox</p>
                  <p className="mt-1 text-xs text-white/70">
                    Digital publishing &amp; online brand development reference
                  </p>
                </div>
                <div className="glass p-4">
                  <p className="font-display text-base font-extrabold text-white">Venzzio</p>
                  <p className="mt-1 text-xs text-white/70">
                    Commercial retail &amp; consumer brand building trajectory
                  </p>
                </div>
                <div className="glass p-4">
                  <p className="font-display text-base font-extrabold text-white">Proflimsa</p>
                  <p className="mt-1 text-xs text-white/70">
                    Established operational business &amp; service brand reference
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Variant 3: Bottom Two-Column Purpose + Direct Contact Grid */}
        <section className="wrap pb-16">
          <div className="grid gap-8 lg:grid-cols-2">
            <article className="card p-6 sm:p-8">
              <span className="eyebrow">Backyard Water Economics</span>
              <h2 className="mt-2 font-display text-2xl font-extrabold text-pfcink">
                Why PoolFillCost.com Exists for US Pool Volume, Utility Rates &amp; Tanker Quotes
              </h2>
              <div className="mt-4 space-y-4 text-sm leading-relaxed text-[#162b38] sm:text-[0.97rem]">
                <p>
                  Filling a 15,000-to-30,000-gallon swimming pool can trigger unexpected tiered
                  municipal water rates and sewer surcharges—or take over 36 continuous hours on a
                  standard residential garden hose while risking well-pump strain. Homeowners rarely
                  get a straight answer before turning on the spigot.
                </p>
                <p>
                  {SITE_NAME} was designed to solve that exact planning gap with clear, honest
                  numbers. By combining pool-shape gallon geometry, rate benchmarks across 120 US
                  cities, garden-hose GPM fill durations, 6,500-gallon bulk water truck cost
                  thresholds, and seasonal evaporation and chemical upkeep estimates, our tools help
                  pool owners save both water and money before fill day.
                </p>
              </div>
            </article>

            <article className="card flex flex-col justify-between bg-pfcsky/55 p-6 sm:p-8">
              <div>
                <span className="eyebrow">Reader &amp; Utility Feedback</span>
                <h2 className="mt-2 font-display text-2xl font-extrabold text-pfcink">
                  Contact PoolFillCost.com for City Rate Corrections &amp; Publisher Inquiries
                </h2>
                <p className="mt-4 text-sm leading-relaxed text-[#162b38] sm:text-[0.97rem]">
                  Did your local water department revise its tiered CCF schedule or seasonal
                  pool-fill sewer credit? Do you have a suggestion for our calculators, an editorial
                  correction, or a commercial partnership inquiry? Write directly to the publisher
                  at{" "}
                  <a
                    href="mailto:info@charlielingan.com"
                    className="font-bold text-pfccyandeep underline underline-offset-2 hover:text-pfcink"
                  >
                    info@charlielingan.com
                  </a>
                  .
                </p>
              </div>

              <div className="mt-6 space-y-4">
                <div className="flex flex-wrap gap-3">
                  <a href="mailto:info@charlielingan.com" className="btn btn-primary text-sm">
                    Email info@charlielingan.com
                  </a>
                  <Link href="/pool-volume-and-fill-cost-calculator/" className="btn btn-ghost text-sm">
                    Open Fill Cost Calculator
                  </Link>
                </div>
                <div className="flex flex-wrap gap-x-5 gap-y-2 border-t border-[var(--line)] pt-4 text-xs font-semibold text-pfccyandeep">
                  <Link href="/about/" className="hover:underline">
                    About Us
                  </Link>
                  <Link href="/editorial-policy/" className="hover:underline">
                    Editorial Policy
                  </Link>
                  <Link href="/affiliate-disclosure/" className="hover:underline">
                    Affiliate Disclosure
                  </Link>
                  <Link href="/privacy-policy/" className="hover:underline">
                    Privacy Policy
                  </Link>
                  <Link href="/terms-of-use/" className="hover:underline">
                    Terms of Use
                  </Link>
                  <Link href="/contact/" className="hover:underline">
                    Contact
                  </Link>
                </div>
              </div>
            </article>
          </div>
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
