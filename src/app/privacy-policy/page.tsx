import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Privacy Policy | PoolFillCost.com",
  description:
    "Privacy Policy for PoolFillCost.com operated by CARLOS EDEN LINGAN BORJA (Lima, Peru · info@charlielingan.com).",
  alternates: { canonical: `${SITE_URL}/privacy-policy/` },
};

export default function PrivacyPolicyPage() {
  return (
    <SimplePage
      title="Privacy Policy"
      subtitle="Last updated: December 2, 2026"
      path="/privacy-policy/"
    >
      <p>
        This Privacy Policy describes how <strong>PoolFillCost.com</strong>, owned and operated by{" "}
        <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong> (contact email:{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>), collects, uses, and safeguards information when you visit our website.
      </p>
      <h2>1. Information We Collect</h2>
      <ul>
        <li>
          <strong>Calculator Inputs:</strong> All pool volume, fill time, water utility rate, and seasonal maintenance calculations execute locally in your browser without requiring registration or personal details.
        </li>
        <li>
          <strong>AI Chat Interactions:</strong> When you use the PoolFillCost AI Advisor widget, your submitted questions, anonymous session/visitor identifier, page URL, and outbound link clicks are stored securely to generate responses and maintain quality.
        </li>
        <li>
          <strong>Server &amp; Analytics Logs:</strong> Standard HTTP request metadata (IP address, browser type, referrer) may be processed by our hosting provider and advertising partners.
        </li>
      </ul>
      <h2>2. Google AdSense &amp; Third-Party Cookies</h2>
      <p>
        We participate in Google AdSense (Publisher ID: <code>pub-1070738569472471</code>) to serve advertisements. Google and its partners may use cookies to serve ads based on your prior visits to this site or other websites. You may manage ad personalization through Google Ads Settings.
      </p>
      <h2>3. Amazon Associates Program</h2>
      <p>
        When you click outbound links to Amazon.com or Amazon.es, Amazon may place tracking cookies to attribute qualifying affiliate purchases in accordance with Amazon&apos;s privacy notice.
      </p>
      <h2>4. Your Rights &amp; Contact</h2>
      <p>
        To request deletion of chat session records or submit any privacy inquiry, contact{" "}
        <strong>{LEGAL_OWNER}</strong> ({LEGAL_LOCATION}) at{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>.
      </p>
    </SimplePage>
  );
}
