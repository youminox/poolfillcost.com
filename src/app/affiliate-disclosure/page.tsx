import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Affiliate Disclosure | PoolFillCost.com",
  description:
    "Amazon Associates Affiliate Disclosure for PoolFillCost.com operated by CARLOS EDEN LINGAN BORJA (Lima, Peru).",
  alternates: { canonical: `${SITE_URL}/affiliate-disclosure/` },
};

export default function AffiliateDisclosurePage() {
  return (
    <SimplePage
      title="Affiliate Disclosure"
      subtitle="Transparent monetization for PoolFillCost.com"
      path="/affiliate-disclosure/"
    >
      <p>
        <strong>PoolFillCost.com</strong> is owned and operated by{" "}
        <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong> (contact:{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>).
      </p>
      <h2>Amazon Associates Program Statement</h2>
      <p>
        PoolFillCost.com is a participant in the Amazon Services LLC Associates Program (tracking ID:{" "}
        <code>poolfillcost.com-20</code>) and the Amazon EU Associates Programme (tracking ID:{" "}
        <code>poolfillcost.com-21</code>), affiliate advertising programs designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com and Amazon.es.
      </p>
      <p>
        <strong>As an Amazon Associate we earn from qualifying purchases.</strong> Clicking an Amazon link on our calculators, guides, or AI chat widget does not increase the price you pay.
      </p>
      <h2>Editorial Independence</h2>
      <p>
        Hardware recommendations (water flow meters, smart hose timers, FAS-DPD test kits, hose pre-filters, solar blankets, and drain pumps) are selected based on thread compatibility (3/4&quot; GHT), measurement accuracy, and durability for residential US pool fills—never paid placements. We do not display unverified prices or fabricated star ratings.
      </p>
    </SimplePage>
  );
}
