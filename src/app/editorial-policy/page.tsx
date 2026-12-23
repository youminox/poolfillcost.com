import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Editorial Policy | PoolFillCost.com",
  description:
    "Editorial standards and engineering methodology for PoolFillCost.com by CARLOS EDEN LINGAN BORJA.",
  alternates: { canonical: `${SITE_URL}/editorial-policy/` },
};

export default function EditorialPolicyPage() {
  return (
    <SimplePage
      title="Editorial Policy & Methodology"
      subtitle="How we verify US pool gallon formulas, municipal water rates, and hardware specs"
      path="/editorial-policy/"
    >
      <p>
        <strong>PoolFillCost.com</strong> is published and maintained by{" "}
        <strong>{LEGAL_OWNER}</strong> ({LEGAL_LOCATION} ·{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>). Our mission is to give US homeowners clear, transparent math before filling or maintaining a swimming pool.
      </p>
      <h2>1. Standardized Volume &amp; Flow Formulas</h2>
      <ul>
        <li>Rectangular / square pools use <code>Length × Width × Avg Depth × 7.48052</code> US gallons.</li>
        <li>Round pools use <code>Diameter² × Avg Depth × 5.87519</code>; oval pools use <code>6.08</code>; kidney/freeform pools apply a <code>0.45 × (A + B)</code> surface coefficient.</li>
        <li>Utility billing guides explicitly convert <strong>1 CCF (100 cubic feet) = 748.052 gallons</strong> alongside per-1,000-gallon schedules.</li>
      </ul>
      <h2>2. Corrections &amp; Updates</h2>
      <p>
        Municipal water and sewer tariffs change annually. If your city utility updates its tiered water table or pool-fill sewer credit policy, please notify{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a> and we will review and update the benchmark promptly.
      </p>
    </SimplePage>
  );
}
