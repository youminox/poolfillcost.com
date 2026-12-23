import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Contact | PoolFillCost.com",
  description:
    "Contact CARLOS EDEN LINGAN BORJA regarding PoolFillCost.com at info@charlielingan.com.",
  alternates: { canonical: `${SITE_URL}/contact/` },
};

export default function ContactPage() {
  return (
    <SimplePage
      title="Contact Us"
      subtitle="Questions, municipal rate updates, or partnership inquiries"
      path="/contact/"
    >
      <p>
        <strong>PoolFillCost.com</strong> is owned and operated by{" "}
        <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong>.
      </p>
      <h2>Direct Email Contact</h2>
      <p>
        For editorial corrections, updated municipal water/sewer rate schedules, privacy requests, or general inquiries, email us directly at:{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>.
      </p>
      <h2>Quick Pool Questions</h2>
      <p>
        Looking for instant help calculating your pool gallons, fill hours, or choosing an Amazon flow meter or water test kit? Open the <strong>PoolFillCost AI Advisor</strong> chat button at the bottom-right corner of any page.
      </p>
    </SimplePage>
  );
}
