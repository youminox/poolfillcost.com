import productsData from "@/data/amazon-products.json";

export const AMAZON_TAG_US = "poolfillcost.com-20";
export const AMAZON_TAG_ES = "poolfillcost.com-21";

export type AmazonStoreRegion = "US" | "ES";

export interface AmazonProduct {
  id: string;
  category: string;
  badge: string;
  brand: string;
  title: string;
  subtitle: string;
  specs: {
    threadOrType: string;
    accuracyOrRange: string;
    powerOrMaterial: string;
    bestUseCase: string;
  };
  bestForPoolType: string;
  features: string[];
  queryUS: string;
  queryES: string;
  ctaLabel: string;
}

export const AMAZON_PRODUCTS: AmazonProduct[] = productsData as AmazonProduct[];

const BY_ID = new Map<string, AmazonProduct>(
  AMAZON_PRODUCTS.map((p) => [p.id, p])
);

export function detectUserAmazonRegion(): AmazonStoreRegion {
  if (typeof window === "undefined") {
    return "US";
  }
  try {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
    const lang = (navigator.language || "").toLowerCase();
    if (
      tz === "Europe/Madrid" ||
      tz === "Atlantic/Canary" ||
      tz === "Europe/Ceuta" ||
      tz.startsWith("Europe/") ||
      lang === "es-es"
    ) {
      return "ES";
    }
    return "US";
  } catch {
    return "US";
  }
}

export function buildAmazonUrl(
  product: AmazonProduct,
  region: AmazonStoreRegion = "US"
): string {
  if (region === "ES") {
    return `https://www.amazon.es/s?k=${encodeURIComponent(
      product.queryES
    )}&tag=${AMAZON_TAG_ES}`;
  }
  return `https://www.amazon.com/s?k=${encodeURIComponent(
    product.queryUS
  )}&tag=${AMAZON_TAG_US}`;
}

export function getAmazonProductById(id: string): AmazonProduct | undefined {
  return BY_ID.get(id);
}

export function getProductsByIds(ids?: string[], count = 3): AmazonProduct[] {
  const out: AmazonProduct[] = [];
  const used = new Set<string>();
  if (Array.isArray(ids)) {
    for (const id of ids) {
      const p = BY_ID.get(id);
      if (p && !used.has(p.id)) {
        used.add(p.id);
        out.push(p);
      }
    }
  }
  for (const p of AMAZON_PRODUCTS) {
    if (out.length >= count) break;
    if (!used.has(p.id)) {
      used.add(p.id);
      out.push(p);
    }
  }
  return out.slice(0, Math.max(count, out.length));
}

export function getContextualAmazonProducts(opts: {
  productIds?: string[];
  pillar?: string;
  slug?: string;
  count?: number;
}): AmazonProduct[] {
  const count = opts.count ?? 3;
  if (opts.productIds && opts.productIds.length > 0) {
    return getProductsByIds(opts.productIds, count);
  }

  const hay = `${opts.pillar || ""} ${opts.slug || ""}`.toLowerCase();
  const scored = AMAZON_PRODUCTS.map((p, idx) => {
    let score = 0;
    if (opts.pillar && p.category === opts.pillar) score += 10;
    if (/meter|flow|gpm|sewer|ccf|monitor|flume|restmo/.test(hay) && p.category === "water-flow-meters-and-smart-monitors") score += 6;
    if (/timer|shutoff|autofill|level|overflow|orbit|linktap|rachio|hudson/.test(hay) && p.category === "smart-hose-timers-and-auto-shutoff-valves") score += 6;
    if (/test|taylor|lamotte|cya|salt|ph|alkalinity|chemistry|startup|chlorine/.test(hay) && p.category === "pool-water-test-kits-and-digital-testers") score += 6;
    if (/hose|well|iron|filter|drain|pump|flexzilla|pleatco|backwash/.test(hay) && p.category === "hose-pre-filters-hoses-and-draining-pumps") score += 6;
    if (/evap|solar|cover|blanket|reel|sequester|stain|heat|season/.test(hay) && p.category === "solar-covers-startup-chemicals-and-maintenance-gear") score += 6;
    const hash = Array.from(hay).reduce((acc, ch) => (acc * 31 + ch.charCodeAt(0)) % 997, 7);
    return { p, score: score * 100 - ((idx + hash) % 37) };
  });

  scored.sort((a, b) => b.score - a.score);
  return scored.slice(0, count).map((s) => s.p);
}
