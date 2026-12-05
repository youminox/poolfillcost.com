import Link from "next/link";
import Header from "./Header";
import Footer from "./Footer";
import Breadcrumbs, { JsonLd } from "./Breadcrumbs";
import ArticleBody from "./ArticleBody";
import ArticleCard from "./ArticleCard";
import AmazonAffiliateBox from "./AmazonAffiliateBox";
import ClientEffects from "./ClientEffects";
import ReadingProgress from "./ReadingProgress";
import OpenChatButton from "./OpenChatButton";
import ResponsiveImg from "./ResponsiveImg";
import { slugify, stripMd } from "./Inline";
import { getContextualAmazonProducts, buildAmazonUrl } from "@/lib/amazon";
import type { Article, Block } from "@/lib/content";
import {
  SITE_URL,
  LEGAL_OWNER,
  LEGAL_LOCATION,
  LEGAL_EMAIL,
  absolute,
  getArticlesIn,
  getByPath,
  getCategory,
} from "@/lib/content";

const fmt = (d: string) =>
  new Date(d + "T12:00:00").toLocaleDateString("en-US", {
    month: "long",
    day: "numeric",
    year: "numeric",
  });

export default function ArticleLayout({ a }: { a: Article }) {
  const cat = getCategory(a.pillar)!;
  const url = `${SITE_URL}${a.path}`;
  const h2s = a.blocks.filter((b) => b.type === "h2") as {
    type: "h2";
    text: string;
  }[];
  const steps = a.blocks.find((b) => b.type === "steps") as
    | { type: "steps"; items: { name: string; text: string }[] }
    | undefined;
  const related = a.related
    .map((p) => getByPath(p))
    .filter(Boolean) as Article[];
  const children = a.isPillar ? getArticlesIn(a.pillar) : [];
  const crumbs = a.isPillar
    ? [{ name: cat.name, href: `/${cat.slug}/` }]
    : [
        { name: cat.name, href: `/${cat.slug}/` },
        { name: a.title, href: a.path },
      ];
  const image = absolute(a.imageUrl);

  const h2Indices = a.blocks
    .map((b, idx) => (b.type === "h2" ? idx : -1))
    .filter((idx) => idx >= 0);
  const splitIndex =
    h2Indices.length >= 3
      ? h2Indices[2]
      : h2Indices.length >= 2
      ? h2Indices[1]
      : Math.ceil(a.blocks.length / 2);
  const firstHalfBlocks: Block[] = a.blocks.slice(0, splitIndex);
  const secondHalfBlocks: Block[] = a.blocks.slice(splitIndex);

  const products = getContextualAmazonProducts({
    productIds: a.amazonProductIds,
    pillar: a.pillar,
    slug: a.slug,
    count: a.isTransactional ? 6 : 3,
  });

  const isVsPage = a.isTransactional && a.slug.includes("-vs-");

  const graph: Record<string, unknown>[] = [
    {
      "@type": a.isPillar ? "CollectionPage" : "Article",
      "@id": `${url}#article`,
      ...(a.isPillar ? { name: a.title } : { headline: a.title }),
      description: a.metaDescription,
      image,
      inLanguage: "en-US",
      datePublished: a.datePublished,
      dateModified: a.dateModified,
      author: { "@id": `${SITE_URL}/#carlos` },
      publisher: { "@id": `${SITE_URL}/#org` },
      mainEntityOfPage: url,
      ...(a.isPillar
        ? {
            hasPart: children.slice(0, 60).map((c) => ({
              "@type": "Article",
              headline: c.title,
              url: `${SITE_URL}${c.path}`,
            })),
          }
        : {}),
    },
  ];
  if (a.faqs?.length) {
    graph.push({
      "@type": "FAQPage",
      "@id": `${url}#faq`,
      mainEntity: a.faqs.map((f) => ({
        "@type": "Question",
        name: stripMd(f.q),
        acceptedAnswer: { "@type": "Answer", text: stripMd(f.a) },
      })),
    });
  }
  if (steps?.items?.length) {
    graph.push({
      "@type": "HowTo",
      "@id": `${url}#howto`,
      name: a.title,
      image,
      totalTime: "PT10M",
      step: steps.items.map((s, i) => ({
        "@type": "HowToStep",
        position: i + 1,
        name: s.name,
        text: stripMd(s.text),
      })),
    });
  }
  if (a.isTransactional && products.length > 0) {
    graph.push({
      "@type": "ItemList",
      "@id": `${url}#products`,
      name: a.title,
      itemListElement: products.map((p, idx) => ({
        "@type": "ListItem",
        position: idx + 1,
        name: p.title,
        url: buildAmazonUrl(p, "US"),
      })),
    });
  }

  return (
    <>
      <ReadingProgress />
      <Header />
      <JsonLd data={{ "@context": "https://schema.org", "@graph": graph }} />
      <main className="pt-[68px]">
        <section className="relative overflow-hidden bg-gradient-to-b from-pfcsky via-white to-white">
          <div className="pointer-events-none absolute -right-32 -top-32 h-96 w-96 rounded-full bg-pfccyan/10 blur-3xl" />
          <div className="pointer-events-none absolute -left-40 top-20 h-80 w-80 rounded-full bg-pfcaqua/10 blur-3xl" />
          <div className="wrap relative pb-10 pt-10">
            <Breadcrumbs items={crumbs} />
            <div className="mt-6 grid items-center gap-10 lg:grid-cols-[1.15fr_1fr]">
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <Link href={`/${cat.slug}/`} className="eyebrow hover:underline">
                    {a.isPillar ? "Pillar Hub" : cat.name}
                  </Link>
                  {a.isTransactional && (
                    <span className="rounded-full bg-amber-300/90 px-2.5 py-0.5 text-[11px] font-extrabold text-slate-950">
                      Amazon US Pool Gear Buying Guide
                    </span>
                  )}
                </div>
                <h1 className="mt-3 text-[2rem] font-extrabold leading-[1.06] sm:text-5xl text-pfcink">
                  {a.title}
                </h1>
                <div className="mt-5 flex flex-wrap items-center gap-x-4 gap-y-2 text-sm text-[var(--muted)]">
                  <span>
                    By{" "}
                    <Link
                      href="/about/"
                      className="font-semibold text-pfcink hover:text-pfccyan"
                    >
                      {LEGAL_OWNER}
                    </Link>
                  </span>
                  <span aria-hidden>·</span>
                  <time dateTime={a.dateModified}>
                    Updated {fmt(a.dateModified)}
                  </time>
                  <span aria-hidden>·</span>
                  <span>{a.readingMinutes || 7} min read</span>
                </div>
                <aside className="mt-6 rounded-2xl border border-[#06b6d4]/30 bg-white/95 p-5 shadow-[0_20px_50px_-34px_rgba(6,182,212,0.4)]">
                  <p className="text-[0.72rem] font-bold uppercase tracking-[0.14em] text-pfccyandeep">
                    Quick Answer
                  </p>
                  <p className="mt-1.5 text-[0.98rem] leading-relaxed text-pfcink">
                    {a.quickAnswer}
                  </p>
                </aside>
              </div>
              <figure className="relative aspect-[16/10] overflow-hidden rounded-3xl shadow-[0_30px_60px_-35px_rgba(4,18,29,0.6)]">
                <ResponsiveImg
                  src={a.imageUrl}
                  srcSmall={a.imageUrl640}
                  alt={a.image?.alt || a.title}
                  sizes="(max-width:1024px) 100vw, 600px"
                  priority
                  className="h-full w-full object-cover"
                />
              </figure>
            </div>
          </div>
        </section>

        <section className="wrap py-8 pb-20">
          <div className="grid gap-12 lg:grid-cols-[minmax(0,1fr)_315px]">
            <article className="min-w-0">
              {a.isTransactional && (
                <AmazonAffiliateBox
                  variant={isVsPage ? "vs" : "verdict"}
                  sectionTitle="Top Rated Pool Fill & Testing Hardware on Amazon"
                  products={products}
                  source={`art-${a.slug}`}
                />
              )}

              <ArticleBody blocks={firstHalfBlocks} />

              <AmazonAffiliateBox
                variant="inline"
                sectionTitle="Recommended Pool Fill Gear Pick"
                products={products}
                source={`art-${a.slug}`}
              />

              <ArticleBody blocks={secondHalfBlocks} />

              <AmazonAffiliateBox
                variant="showcase"
                sectionTitle={
                  a.isTransactional
                    ? "Complete Amazon Pool Hardware Comparison"
                    : "Essential Flow Meters, Smart Timers & Test Kits on Amazon"
                }
                sectionSubtitle="Verified for standard US 3/4-inch GHT garden spigots, municipal water fills, and fresh-fill pool startups."
                products={products}
                source={`art-${a.slug}`}
              />

              {a.faqs?.length > 0 && (
                <div className="mt-12">
                  <h2 className="font-display text-2xl sm:text-3xl font-extrabold text-pfcink">
                    Frequently Asked Questions
                  </h2>
                  <div className="mt-5 space-y-3">
                    {a.faqs.map((f, i) => (
                      <details
                        key={i}
                        className="group rounded-2xl border border-[var(--line)] bg-white p-5 open:border-[#06b6d4]/50 open:shadow-sm"
                      >
                        <summary className="cursor-pointer list-none font-display text-base font-bold text-pfcink flex items-center justify-between gap-3">
                          <span>{f.q}</span>
                          <span className="text-pfccyan group-open:rotate-45 transition text-xl">
                            +
                          </span>
                        </summary>
                        <p className="mt-3 text-sm leading-relaxed text-[var(--muted)]">
                          {f.a}
                        </p>
                      </details>
                    ))}
                  </div>
                </div>
              )}

              {a.isPillar && children.length > 0 && (
                <div className="mt-14">
                  <h2 className="font-display text-2xl sm:text-3xl font-extrabold text-pfcink">
                    All Guides in {cat.name} ({children.length})
                  </h2>
                  <div className="mt-6 grid gap-6 sm:grid-cols-2">
                    {children.map((c) => (
                      <ArticleCard key={c.slug} a={c} />
                    ))}
                  </div>
                </div>
              )}

              {related.length > 0 && (
                <div className="mt-14">
                  <h2 className="font-display text-2xl font-extrabold text-pfcink">
                    Related Pool Fill Guides &amp; Calculators
                  </h2>
                  <div className="mt-5 grid gap-5 sm:grid-cols-2">
                    {related.map((r) => (
                      <ArticleCard key={r.slug} a={r} />
                    ))}
                  </div>
                </div>
              )}

              <div className="mt-12 rounded-2xl border border-[var(--line)] bg-slate-50 p-5 text-xs text-slate-600">
                <p className="font-bold text-slate-800">
                  Editorial &amp; Utility Rate Transparency
                </p>
                <p className="mt-1 leading-relaxed">
                  Published by {LEGAL_OWNER} ({LEGAL_LOCATION} · {LEGAL_EMAIL}). Municipal water tiers, wastewater sewer credits, and bulk water truck rates vary by local district and delivery distance; confirm current billing tiers with your water utility before draining or filling.
                </p>
              </div>
            </article>

            <aside className="space-y-6 lg:sticky lg:top-24 lg:self-start">
              {h2s.length > 0 && (
                <div className="rounded-2xl border border-[var(--line)] bg-white p-5 shadow-sm">
                  <p className="text-xs font-extrabold uppercase tracking-wider text-pfccyandeep">
                    On This Page
                  </p>
                  <ul className="toc mt-3 space-y-2 text-xs font-semibold">
                    {h2s.map((h) => (
                      <li key={h.text}>
                        <a href={`#${slugify(h.text)}`} className="block py-0.5 leading-snug">
                          {h.text}
                        </a>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              <AmazonAffiliateBox
                variant="sidebar"
                sectionTitle="Recommended Pool Gear"
                products={products}
                source={`sidebar-${a.slug}`}
              />

              <div className="rounded-2xl border border-[var(--line)] bg-pfcsky/70 p-5">
                <p className="text-xs font-extrabold uppercase tracking-wider text-pfccyandeep">
                  Custom Pool Fill Math
                </p>
                <p className="mt-1.5 text-xs text-slate-700 leading-relaxed">
                  Enter your pool dimensions, hose GPM, and local utility rate or water truck quote for exact numbers.
                </p>
                <div className="mt-4 flex flex-col gap-2">
                  <Link
                    href="/pool-volume-and-fill-cost-calculator/"
                    className="btn btn-primary !py-2.5 text-xs w-full"
                  >
                    Open 3-in-1 Pool Calculator
                  </Link>
                  <OpenChatButton
                    className="btn btn-ghost !py-2.5 text-xs w-full"
                    prompt={`Estimate pool fill cost and gear for ${a.title}`}
                  >
                    Ask AI Advisor
                  </OpenChatButton>
                </div>
              </div>
            </aside>
          </div>
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
