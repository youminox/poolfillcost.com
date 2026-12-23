import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Cookie Policy | PoolFillCost.com",
  description:
    "Cookie Policy for PoolFillCost.com operated by CARLOS EDEN LINGAN BORJA (Lima, Peru).",
  alternates: { canonical: `${SITE_URL}/cookie-policy/` },
};

export default function CookiePolicyPage() {
  return (
    <SimplePage
      title="Cookie Policy"
      subtitle="Last updated: December 2, 2026"
      path="/cookie-policy/"
    >
      <p>
        This Cookie Policy explains how <strong>PoolFillCost.com</strong>, operated by{" "}
        <strong>{LEGAL_OWNER}</strong> (domiciled in <strong>{LEGAL_LOCATION}</strong> ·{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>), uses browser storage and third-party cookies.
      </p>
      <h2>1. Essential Storage</h2>
      <p>
        Our online AI Pool Advisor uses local browser storage (<code>pfc_visitor_id</code> and{" "}
        <code>pfc_chat_session_id</code>) solely to preserve your conversation thread while browsing calculators and pool guides.
      </p>
      <h2>2. Advertising &amp; Affiliate Cookies</h2>
      <ul>
        <li>
          <strong>Google AdSense (<code>pub-1070738569472471</code>):</strong> Uses cookies to display relevant ads and prevent repetitive impressions.
        </li>
        <li>
          <strong>Amazon Associates (<code>poolfillcost.com-20</code> / <code>poolfillcost.com-21</code>):</strong> Sets referral cookies when you click outbound product cards to Amazon.com or Amazon.es.
        </li>
      </ul>
      <h2>3. Managing Cookies</h2>
      <p>
        You can clear or block cookies anytime in your browser settings. Questions? Contact{" "}
        <strong>{LEGAL_OWNER}</strong> ({LEGAL_LOCATION}) at{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>.
      </p>
    </SimplePage>
  );
}
