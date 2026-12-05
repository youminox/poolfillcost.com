import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers":
    "authorization, x-client-info, apikey, content-type, x-sync-key",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};

const OPENAI_API_KEY = Deno.env.get("OPENAI_API_KEY") || "";
const SUPABASE_URL = Deno.env.get("SUPABASE_URL") || "";
const SUPABASE_SERVICE_ROLE_KEY =
  Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "";

const supabase = createClient(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY);

const SITE = "https://poolfillcost.com";
const ALLOWED_MODELS = ["gpt-4o-mini", "gpt-4o"];
const AMAZON_TAG_US = "poolfillcost.com-20";
const AMAZON_TAG_ES = "poolfillcost.com-21";
const SYNC_KEY = "pfc-sync-2026";

interface AmazonCard {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  urlUS: string;
  urlES: string;
}

const AMAZON_PICKS: Record<string, AmazonCard> = {
  "restmo-brass-water-flow-meter": {
    id: "restmo-brass-water-flow-meter",
    badge: "Best Overall Flow Meter",
    title: "RESTMO Brass Water Flow Meter (3/4\" GHT, Gallon & GPM LCD)",
    subtitle: "Heavy-duty brass swivel inlet tracks exact gallons filled for sewer credit proof and chemical dosing.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("RESTMO Brass Water Flow Meter 3/4 GHT")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("RESTMO medidor caudal agua manguera")}&tag=${AMAZON_TAG_ES}`,
  },
  "restmo-wifi-smart-water-meter": {
    id: "restmo-wifi-smart-water-meter",
    badge: "Wi-Fi Volume Tracking",
    title: "RESTMO Wi-Fi Smart Water Flow Meter & App Monitor",
    subtitle: "Streams real-time GPM and cumulative gallons to your phone while filling an inground or vinyl pool.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("RESTMO WiFi Smart Water Flow Meter")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Medidor flujo agua inteligente WiFi manguera")}&tag=${AMAZON_TAG_ES}`,
  },
  "orbit-bhyve-xd-smart-timer": {
    id: "orbit-bhyve-xd-smart-timer",
    badge: "Smart Auto-Shutoff Timer",
    title: "Orbit B-hyve XD Smart Hose Watering Timer with Wi-Fi Hub",
    subtitle: "Set automatic timed shutoff cycles to prevent costly pool overflows during multi-hour fills.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Orbit B-hyve XD Smart Hose Timer WiFi Hub")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Orbit B-hyve programador riego WiFi")}&tag=${AMAZON_TAG_ES}`,
  },
  "linktap-g2s-wireless-timer": {
    id: "linktap-g2s-wireless-timer",
    badge: "Volume-Based Shutoff",
    title: "LinkTap G2S Wireless Water Timer with Built-In Flow Meter",
    subtitle: "Automatically closes the valve at your exact target gallon count with fall-off and freeze alerts.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("LinkTap G2S Wireless Water Timer Flow Meter")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("LinkTap G2S temporizador agua inteligente")}&tag=${AMAZON_TAG_ES}`,
  },
  "rachio-smart-hose-timer-kit": {
    id: "rachio-smart-hose-timer-kit",
    badge: "App Flow Monitoring",
    title: "Rachio Smart Hose Timer with Wi-Fi Hub & Flow Sensor",
    subtitle: "Remote start/stop control and flow verification for weekly evaporation top-offs.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Rachio Smart Hose Timer WiFi Hub")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Programador grifo inteligente WiFi")}&tag=${AMAZON_TAG_ES}`,
  },
  "taylor-k2006c-fas-dpd-kit": {
    id: "taylor-k2006c-fas-dpd-kit",
    badge: "Pro Startup Lab Standard",
    title: "Taylor K-2006C Complete FAS-DPD Pool Water Test Kit (2 oz)",
    subtitle: "Drop-count FAS-DPD chlorine, pH, alkalinity, calcium hardness, and CYA testing for fresh fills.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Taylor K-2006C Complete FAS-DPD Pool Test Kit")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Taylor K-2006 test agua piscina")}&tag=${AMAZON_TAG_ES}`,
  },
  "taylor-k1766-salt-test-kit": {
    id: "taylor-k1766-salt-test-kit",
    badge: "Saltwater Pool Essential",
    title: "Taylor K-1766 Sodium Chloride (Salt) Drop Test Kit",
    subtitle: "Pinpoint ppm salt accuracy before powering on a saltwater chlorine generator after a fresh fill.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Taylor K-1766 Salt Water Test Kit")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Test salinidad gotas piscina sal")}&tag=${AMAZON_TAG_ES}`,
  },
  "lamotte-colorq-2x-pro-7": {
    id: "lamotte-colorq-2x-pro-7",
    badge: "Digital Photometer",
    title: "LaMotte ColorQ 2x PRO 7 Digital Pool Water Photometer",
    subtitle: "Eliminates color-matching guesswork with digital readings for FC, TC, pH, TA, CH, and CYA.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("LaMotte ColorQ 2x PRO 7 Digital Pool Test Kit")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Fotometro digital analisis agua piscina")}&tag=${AMAZON_TAG_ES}`,
  },
  "pleatco-purestart-hose-prefilter": {
    id: "pleatco-purestart-hose-prefilter",
    badge: "Well & Hard Water Shield",
    title: "Pleatco PureStart Pool & Spa Garden Hose Pre-Filter",
    subtitle: "Reduces iron, copper, calcium, and sediment from well or municipal water during initial pool fills.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Pleatco PureStart Pool Hose Pre-Filter")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Prefiltro manguera llenado piscina metales")}&tag=${AMAZON_TAG_ES}`,
  },
  "flexzilla-3-4-garden-hose-50ft": {
    id: "flexzilla-3-4-garden-hose-50ft",
    badge: "High-Flow 3/4\" Hose",
    title: "Flexzilla 3/4-Inch Heavy-Duty High-Flow Garden Hose (50 ft)",
    subtitle: "Upgrades standard 5/8-inch spigots to maximize GPM and shave hours off a 15,000+ gallon fill.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Flexzilla 3/4 inch garden hose 50 ft")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Manguera jardin 19mm alto caudal 15m")}&tag=${AMAZON_TAG_ES}`,
  },
  "sun2solar-12mil-solar-cover": {
    id: "sun2solar-12mil-solar-cover",
    badge: "Cut Evaporation Up to 90%",
    title: "Sun2Solar Clear/Blue 12-Mil Rectangular & Round Solar Pool Cover",
    subtitle: "Slashes daily evaporation water loss, refill bills, and chlorine burn-off across summer months.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Sun2Solar 12-Mil Solar Pool Cover")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Manta termica solar piscina 400 micras")}&tag=${AMAZON_TAG_ES}`,
  },
  "hudson-automatic-pool-leveler": {
    id: "hudson-automatic-pool-leveler",
    badge: "Automatic Autofill",
    title: "Hudson Valve & Pool Sentry Automatic Pool Water Leveler",
    subtitle: "Maintains safe skimmer water height automatically during hot, dry, or windy swim weeks.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Pool Sentry M-3000 Automatic Pool Water Leveler")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Regulador nivel agua automatico piscina")}&tag=${AMAZON_TAG_ES}`,
  },
  "jacks-magic-purple-stuff": {
    id: "jacks-magic-purple-stuff",
    badge: "Metal Stain Prevention",
    title: "Jack's Magic The Purple Stuff Metal Sequestering Agent (1 qt)",
    subtitle: "Locks dissolved well-water iron and copper before initial chlorination prevents green or brown water.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Jacks Magic The Purple Stuff Pool Metal")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Secuestrante metales hierro cobre piscina")}&tag=${AMAZON_TAG_ES}`,
  },
  "little-giant-drain-cover-pump": {
    id: "little-giant-drain-cover-pump",
    badge: "Fast Drain & Dilute Pump",
    title: "Little Giant APCP-1700 Automatic Pool Cover & Drain Pump",
    subtitle: "Drains excess rainwater or lowers high-CYA pool water safely prior to a partial fresh refill.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Little Giant APCP-1700 Pool Pump")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Bomba sumergible vaciado piscina automatica")}&tag=${AMAZON_TAG_ES}`,
  },
};

function json(body: unknown, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders, "Content-Type": "application/json" },
  });
}

function estimateCostUsd(model: string, pt: number, ct: number): number {
  if (model === "gpt-4o") {
    return (pt * 2.5 + ct * 10) / 1_000_000;
  }
  return (pt * 0.15 + ct * 0.6) / 1_000_000;
}

const SYSTEM_PROMPT = `You are the PoolFillCost.com AI Pool Fill & Maintenance Advisor (100% American English, US residential pool market).
Your job is to help US homeowners estimate pool volume in gallons, municipal vs. well fill costs, fill time by hose GPM, water truck quotes, sewer credit savings, and seasonal upkeep:
1. Pool Volume Math (US Gallons):
   - Rectangular / Square: Length (ft) * Width (ft) * AvgDepth (ft) * 7.48052. AvgDepth = (Shallow + Deep) / 2.
   - Round: Diameter^2 * AvgDepth * 5.875 (which is pi/4 * 7.48052).
   - Oval: Length * Width * AvgDepth * 6.08.
   - Kidney / Freeform: 0.45 * (WidthA + WidthB) * Length * AvgDepth * 7.48052.
2. Municipal Water & Sewer Rates:
   - US utilities bill per 1,000 gallons or per CCF (1 CCF = 748 gallons).
   - Combined water + sewer averages $10–$22 per 1,000 gallons in many US cities ($150–$420 for a 15,000-gallon fill), though many utilities grant a one-time annual "pool fill sewer credit" if you notify them or meter the hose fill—cutting the bill by 40%–65%.
3. Garden Hose GPM & Fill Time vs. Bulk Water Delivery Truck:
   - Standard 5/8" hose @ 40–50 PSI: ~8–9 GPM (15,000 gal = ~28–31 hours).
   - High-flow 3/4" hose: ~14–16 GPM (~16–18 hours). Dual spigots: ~20 GPM (~12.5 hours).
   - Private well pumps should run in duty/rest cycles (e.g., 45–60 min on, 20–30 min off) to prevent overheating, and iron/metals should be filtered + sequestered.
   - Bulk water trucks typically haul 6,000–7,000 gallons per load ($275–$550/load depending on distance), filling 18,000 gallons in 2–3 loads (~2–3 hours total)—often worth it for vinyl liner seating, new plaster startups, or weak private wells.
4. Recommend up to 2 relevant Amazon products (flow meters, smart shutoff timers, Taylor FAS-DPD / LaMotte digital test kits, Pleatco pre-filters, 3/4" hoses, solar covers, drain pumps, Jack's Magic metal sequestering agent) matched to the user's question (NEVER invent star ratings, review counts, or fixed Amazon prices).
5. Always reply concisely in clear US English (max ~195 words).

Return strictly valid JSON with keys:
{
  "reply": "string (clear math + actionable advice in US English)",
  "suggested_options": ["2 to 3 short English follow-up chips"],
  "product_ids": ["0 to 2 IDs from the provided Amazon catalog list"],
  "article_slugs": ["0 to 3 slugs from the provided relevant articles list"]
}`;

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });

  try {
    if (req.method === "GET") {
      const { data: cfg } = await supabase
        .from("poolfillcost_chat_config")
        .select("is_enabled, ai_model, welcome_message")
        .eq("id", "default")
        .maybeSingle();

      return json({
        is_enabled: cfg ? Boolean(cfg.is_enabled) : true,
        ai_model: cfg?.ai_model || "gpt-4o-mini",
        welcome_message:
          cfg?.welcome_message ||
          "Hi! I'm the PoolFillCost AI Advisor. Ask me how many gallons your pool holds, what filling costs in your US city, hose vs. water delivery truck quotes, sewer credit tips, or the best flow meters, timers, and water test kits.",
      });
    }

    if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
    const body = await req.json().catch(() => ({}));
    const action = String(body.action || "chat");

    if (action === "sync_articles") {
      const key = req.headers.get("x-sync-key") || "";
      if (key !== SYNC_KEY) return json({ error: "Unauthorized" }, 401);
      const rows = Array.isArray(body.articles) ? body.articles : [];
      if (!rows.length) return json({ synced: 0 });
      const now = new Date().toISOString();
      const clean = rows.map((r: Record<string, unknown>) => ({
        slug: String(r.slug || ""),
        title: String(r.title || ""),
        category: String(r.category || ""),
        category_name: String(r.category_name || ""),
        excerpt: String(r.excerpt || ""),
        featured_image: String(r.featured_image || ""),
        read_time: String(r.read_time || "7 min"),
        search_text: String(r.search_text || ""),
        active: r.active !== false,
        updated_at: now,
      }));
      const { error } = await supabase
        .from("poolfillcost_articles")
        .upsert(clean, { onConflict: "slug" });
      if (error) return json({ error: error.message }, 500);
      return json({ ok: true, synced: clean.length });
    }

    if (action === "track_click") {
      const sessionId = body.session_id || null;
      const visitorId = String(body.visitor_id || "");
      const articleSlug = String(body.article_slug || "");
      const articleTitle = String(body.article_title || "");
      const category = String(body.category || "amazon");
      const targetUrl = String(body.target_url || "");
      const pageUrl = String(body.page_url || "");

      await supabase.from("poolfillcost_chat_clicks").insert({
        session_id: sessionId,
        visitor_id: visitorId,
        article_slug: articleSlug,
        article_title: articleTitle,
        category,
        target_url: targetUrl,
        page_url: pageUrl,
      });

      if (sessionId) {
        const { data: sess } = await supabase
          .from("poolfillcost_chat_sessions")
          .select("clicks_count, clicked_urls")
          .eq("id", sessionId)
          .maybeSingle();
        if (sess) {
          const urls = Array.isArray(sess.clicked_urls) ? sess.clicked_urls : [];
          if (targetUrl && !urls.includes(targetUrl)) urls.push(targetUrl);
          await supabase
            .from("poolfillcost_chat_sessions")
            .update({
              clicks_count: (sess.clicks_count || 0) + 1,
              clicked_urls: urls.slice(-20),
            })
            .eq("id", sessionId);
        }
      }
      return json({ ok: true });
    }

    const { data: cfg } = await supabase
      .from("poolfillcost_chat_config")
      .select("*")
      .eq("id", "default")
      .maybeSingle();

    if (cfg && cfg.is_enabled === false) {
      return json({ error: "Chat is currently paused." }, 503);
    }

    const model = ALLOWED_MODELS.includes(String(cfg?.ai_model))
      ? String(cfg.ai_model)
      : "gpt-4o-mini";
    const temperature = Number(cfg?.temperature ?? 0.35);
    const maxMsgs = Number(cfg?.max_messages_per_session ?? 25);
    const customInstr = String(cfg?.custom_instructions || "").trim();

    const userMessage = String(body.message || "").trim().slice(0, 1500);
    if (!userMessage) return json({ error: "Empty message" }, 400);

    const visitorId = String(body.visitor_id || "anon").slice(0, 120);
    const pageUrl = String(body.page_url || SITE).slice(0, 300);
    const userAgent = (req.headers.get("user-agent") || "").slice(0, 280);
    let sessionId: string | null = body.session_id ? String(body.session_id) : null;

    if (!sessionId) {
      const { data: created } = await supabase
        .from("poolfillcost_chat_sessions")
        .insert({
          visitor_id: visitorId,
          page_url: pageUrl,
          user_agent: userAgent,
          first_user_message: userMessage,
          last_user_message: userMessage,
          messages_count: 1,
          model_used: model,
        })
        .select("id")
        .single();
      sessionId = created?.id || null;
    }

    let history: Array<{ role: string; content: string }> = [];
    if (sessionId) {
      const { data: prev } = await supabase
        .from("poolfillcost_chat_messages")
        .select("role, content")
        .eq("session_id", sessionId)
        .order("created_at", { ascending: true })
        .limit(12);
      if (prev) history = prev;
      if (history.length >= maxMsgs * 2) {
        return json({
          session_id: sessionId,
          reply: "You have reached the message limit for this session. Use our interactive Pool Volume, Water Truck vs. Hose, or Seasonal Maintenance Calculators, or refresh to start a new thread.",
          suggested_options: ["Open Pool Fill Calculator", "Compare Hose vs Water Truck"],
          recommended_articles: [],
          recommended_products: [],
        });
      }
      await supabase.from("poolfillcost_chat_messages").insert({
        session_id: sessionId,
        role: "user",
        content: userMessage,
        model,
      });
    }

    const terms = userMessage
      .toLowerCase()
      .replace(/[^a-z0-9\s]/g, " ")
      .split(/\s+/)
      .filter((w) => w.length > 2)
      .slice(0, 6);

    let matchedArticles: Array<{
      slug: string;
      title: string;
      category: string;
      category_name: string;
      url: string;
      excerpt: string;
    }> = [];

    if (terms.length > 0) {
      const { data: artRows } = await supabase
        .from("poolfillcost_articles")
        .select("slug, title, category, category_name, excerpt, search_text")
        .eq("active", true)
        .limit(500);

      if (artRows && artRows.length > 0) {
        const scored = artRows.map((a) => {
          const hay = `${a.title} ${a.search_text || ""} ${a.category_name}`.toLowerCase();
          let sc = 0;
          for (const t of terms) if (hay.includes(t)) sc += 1;
          return { a, sc };
        });
        scored.sort((x, y) => y.sc - x.sc);
        matchedArticles = scored
          .filter((s) => s.sc > 0)
          .slice(0, 6)
          .map(({ a }) => ({
            slug: a.slug,
            title: a.title,
            category: a.category,
            category_name: a.category_name,
            url: `${SITE}/${a.category}/${a.slug}/`,
            excerpt: a.excerpt || "",
          }));
      }
    }

    const productContext = Object.values(AMAZON_PICKS)
      .map((p) => `- ${p.id}: ${p.title} (${p.subtitle})`)
      .join("\n");
    const articleContext = matchedArticles.length
      ? matchedArticles.map((a) => `- ${a.slug} (${a.category}): ${a.title}`).join("\n")
      : "- pool-volume-and-fill-cost-calculator: Interactive US Pool Volume & Fill Cost Calculator";

    const messagesPayload = [
      {
        role: "system",
        content: `${SYSTEM_PROMPT}${customInstr ? `\n\nExtra admin instructions:\n${customInstr}` : ""}\n\nAvailable Amazon product IDs:\n${productContext}\n\nRelevant site articles:\n${articleContext}`,
      },
      ...history.map((m) => ({
        role: m.role === "assistant" ? "assistant" : "user",
        content: m.content,
      })),
      { role: "user", content: userMessage },
    ];

    const aiRes = await fetch("https://api.openai.com/v1/chat/completions", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${OPENAI_API_KEY}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        model,
        temperature,
        max_tokens: 540,
        response_format: { type: "json_object" },
        messages: messagesPayload,
      }),
    });

    const aiJson = await aiRes.json();
    const rawContent = aiJson?.choices?.[0]?.message?.content || "{}";
    let parsed: {
      reply?: string;
      suggested_options?: string[];
      product_ids?: string[];
      article_slugs?: string[];
    } = {};
    try {
      parsed = JSON.parse(rawContent);
    } catch {
      parsed = { reply: rawContent };
    }

    const reply =
      String(parsed.reply || "").trim() ||
      "For a quick benchmark, a 16x32 ft rectangular pool with a 4.5 ft average depth holds about 17,235 gallons. At a $12/1,000 gal water rate, filling costs ~$207 and takes ~36 hours on an 8 GPM 5/8-inch hose (or ~20 hours on a 14 GPM 3/4-inch hose). Share your pool dimensions and city for an exact estimate.";
    const suggestedOptions = Array.isArray(parsed.suggested_options)
      ? parsed.suggested_options.slice(0, 3).map(String)
      : [
          "16x32 pool fill cost & hours",
          "Hose vs. water truck delivery quote",
          "Best hose flow meter for sewer credit",
        ];

    const chosenProds = (Array.isArray(parsed.product_ids) ? parsed.product_ids : [])
      .map((id) => AMAZON_PICKS[id])
      .filter(Boolean)
      .slice(0, 2);

    const chosenSlugs = new Set(Array.isArray(parsed.article_slugs) ? parsed.article_slugs : []);
    const chosenArticles = matchedArticles
      .filter((a) => chosenSlugs.has(a.slug))
      .slice(0, 3);
    if (chosenArticles.length === 0 && matchedArticles.length > 0) {
      chosenArticles.push(...matchedArticles.slice(0, 2));
    }

    const pt = Number(aiJson?.usage?.prompt_tokens || 0);
    const ct = Number(aiJson?.usage?.completion_tokens || 0);
    const tt = Number(aiJson?.usage?.total_tokens || pt + ct);
    const costUsd = estimateCostUsd(model, pt, ct);

    if (sessionId) {
      await supabase.from("poolfillcost_chat_messages").insert({
        session_id: sessionId,
        role: "assistant",
        content: reply,
        recommended_articles: chosenArticles,
        suggested_options: suggestedOptions,
        model,
        prompt_tokens: pt,
        completion_tokens: ct,
        total_tokens: tt,
        cost_usd: costUsd,
      });

      const { data: sess } = await supabase
        .from("poolfillcost_chat_sessions")
        .select("messages_count, prompt_tokens, completion_tokens, total_tokens, estimated_cost_usd")
        .eq("id", sessionId)
        .maybeSingle();

      await supabase
        .from("poolfillcost_chat_sessions")
        .update({
          last_user_message: userMessage,
          messages_count: (sess?.messages_count || 1) + 1,
          recommended_articles: chosenArticles,
          prompt_tokens: (sess?.prompt_tokens || 0) + pt,
          completion_tokens: (sess?.completion_tokens || 0) + ct,
          total_tokens: (sess?.total_tokens || 0) + tt,
          estimated_cost_usd: Number(sess?.estimated_cost_usd || 0) + costUsd,
          model_used: model,
          last_message_at: new Date().toISOString(),
        })
        .eq("id", sessionId);
    }

    await supabase.from("token_usage").insert({
      source: "poolfillcost.com",
      content_type: "ai_chat",
      model,
      prompt_tokens: pt,
      completion_tokens: ct,
      total_tokens: tt,
      images_generated: 0,
      estimated_cost_usd: costUsd,
      slug: sessionId || "anon",
    });

    return json({
      session_id: sessionId,
      model,
      reply,
      suggested_options: suggestedOptions,
      recommended_articles: chosenArticles,
      recommended_products: chosenProds,
    });
  } catch (err) {
    console.error("poolfillcost-chat error:", err);
    return json({ error: String((err as Error).message || err) }, 500);
  }
});
