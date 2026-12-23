import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Terms of Use | PoolFillCost.com",
  description:
    "Terms of Use for PoolFillCost.com owned and operated by CARLOS EDEN LINGAN BORJA (Lima, Peru).",
  alternates: { canonical: `${SITE_URL}/terms-of-use/` },
};

export default function TermsOfUsePage() {
  return (
    <SimplePage
      title="Terms of Use"
      subtitle="Last updated: December 2, 2026"
      path="/terms-of-use/"
    >
      <p>
        By accessing <strong>PoolFillCost.com</strong>, owned and operated by{" "}
        <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong> (email:{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>), you agree to these Terms of Use.
      </p>
      <h2>1. Informational Estimates Only</h2>
      <p>
        Pool gallon formulas, municipal water and sewer rate tables, garden hose GPM projections, bulk water truck quotes, and chemical dosing guides are provided for general educational and planning purposes. Actual utility bills vary based on tiered rate thresholds, local sewer credit policies, meter fees, drought surcharges, and plumbing conditions. Always verify live tariffs with your water utility and confirm hardware compatibility before installation.
      </p>
      <h2>2. Intellectual Property</h2>
      <p>
        All calculators, original editorial guides, data tables, and visual assets published on PoolFillCost.com are the property of <strong>{LEGAL_OWNER}</strong> unless otherwise noted. Automated scraping or bulk republishing without written permission is prohibited.
      </p>
      <h2>3. Limitation of Liability</h2>
      <p>
        PoolFillCost.com and <strong>{LEGAL_OWNER}</strong> shall not be liable for property damage, well pump wear, municipal fines, or billing disputes arising from reliance on generalized site benchmarks. Always follow local plumbing backflow codes, manufacturer startup specs, and water utility ordinances.
      </p>
      <h2>4. Contact</h2>
      <p>
        Questions regarding these terms may be sent to{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a> ({LEGAL_OWNER}, {LEGAL_LOCATION}).
      </p>
    </SimplePage>
  );
}
