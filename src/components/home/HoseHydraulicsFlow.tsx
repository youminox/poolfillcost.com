export default function HoseHydraulicsFlow() {
  return (
    <section className="bg-[#04121d] py-20 text-white overflow-hidden">
      <div className="wrap grid items-center gap-12 lg:grid-cols-[1fr_1.08fr]">
        <div data-reveal>
          <span className="eyebrow !text-[#67e8f9]">Hose Diameter &amp; Evaporation Math</span>
          <h2 className="section-title mt-3 text-white">
            Why a 3/4&quot; Hose &amp; Solar Cover Transform Pool Water Economics
          </h2>
          <p className="mt-4 text-base text-white/75 leading-relaxed">
            Water flow scales with cross-sectional hose area, not just spigot pressure. Stepping from a{" "}
            <strong className="text-white">5/8&quot; hose (~8.5 GPM)</strong> to a{" "}
            <strong className="text-white">3/4&quot; contractor hose (~14.5 GPM)</strong> cuts a 15,000-gallon fill from 29.4 hours to 17.2 hours—and pairing a{" "}
            <strong className="text-[#67e8f9]">12-mil solar blanket</strong> stops up to 78% of weekly summer evaporation refills.
          </p>

          <div className="mt-6 grid gap-3 sm:grid-cols-3">
            {[
              { title: '5/8" Standard Hose', loss: "29.4 hrs / 15k gal", eff: "~8.5 GPM" },
              { title: '3/4" High-Flow Hose', loss: "17.2 hrs / 15k gal", eff: "~14.5 GPM" },
              { title: "Dual Spigots (2 Hoses)", loss: "12.5 hrs / 15k gal", eff: "~20.0 GPM" },
            ].map((item) => (
              <div key={item.title} className="rounded-2xl border border-white/15 bg-white/5 p-4">
                <p className="text-xs font-bold text-[#38bdf8]">{item.title}</p>
                <p className="mt-1 font-display text-lg font-extrabold text-white">{item.eff}</p>
                <p className="text-[11px] text-white/60">{item.loss}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="gel-scene rounded-3xl border border-white/15 bg-[#082132] p-6 shadow-2xl" data-reveal>
          <p className="text-xs font-bold uppercase tracking-wider text-white/60 mb-3">
            Animated Fill Flow · Spigot GPM vs. Daily Surface Evaporation
          </p>
          <svg viewBox="0 0 520 260" className="w-full h-auto" role="img" aria-label="Pool hose GPM fill flow and solar evaporation shield diagram">
            <rect x="10" y="10" width="500" height="240" rx="18" fill="#04121d" stroke="rgba(255,255,255,0.12)" />
            <line x1="50" y1="205" x2="480" y2="205" stroke="rgba(255,255,255,0.18)" strokeWidth="1.5" />
            <line x1="50" y1="45" x2="50" y2="205" stroke="rgba(255,255,255,0.18)" strokeWidth="1.5" />
            <rect x="52" y="45" width="210" height="160" fill="rgba(6,182,212,0.14)" />
            <rect x="262" y="45" width="218" height="160" fill="rgba(16,185,129,0.10)" />
            {/* 3/4" steep fill curve */}
            <path
              d="M 55 198 Q 125 130 220 58 L 262 58"
              fill="none"
              stroke="#67e8f9"
              strokeWidth="4.5"
              strokeLinecap="round"
              className="fiber-strand"
            />
            {/* 5/8" slower curve */}
            <path
              d="M 55 198 Q 185 155 340 95 L 445 58"
              fill="none"
              stroke="#fbbf24"
              strokeWidth="3"
              strokeLinecap="round"
              strokeDasharray="6 6"
            />
            <text x="68" y="34" fill="#67e8f9" fontSize="11.5" fontWeight="700">
              3/4&quot; Hose (14.5 GPM): 17.2 hrs
            </text>
            <text x="276" y="34" fill="#fbbf24" fontSize="11" fontWeight="700">
              5/8&quot; Hose (8.5 GPM): 29.4 hrs
            </text>
            <text x="54" y="226" fill="rgba(255,255,255,0.65)" fontSize="11">0 Gal</text>
            <text x="228" y="226" fill="#67e8f9" fontSize="11" fontWeight="700">15,000 Gal Full</text>
            <text x="415" y="226" fill="#fbbf24" fontSize="11">30+ Hours</text>
          </svg>
        </div>
      </div>
    </section>
  );
}
