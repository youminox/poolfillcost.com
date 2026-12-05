export const CHAT_ENDPOINT =
  "https://ehwjvuhbimqakvzqbvvg.supabase.co/functions/v1/poolfillcost-chat";

export const OPEN_CHAT_EVENT = "pfc:open-chat";

export function openPoolFillChat(prompt?: string) {
  if (typeof window === "undefined") return;
  window.dispatchEvent(
    new CustomEvent(OPEN_CHAT_EVENT, { detail: prompt ? { prompt } : {} })
  );
}

export function trackClick(
  source: string,
  opts: {
    article_slug: string;
    article_title: string;
    category: string;
    target_url: string;
  }
) {
  if (typeof window === "undefined") return;
  const visitorId = window.localStorage.getItem("pfc_visitor_id") || "web";
  const sessionId = window.localStorage.getItem("pfc_chat_session_id") || null;
  fetch(CHAT_ENDPOINT, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      action: "track_click",
      session_id: sessionId,
      visitor_id: visitorId,
      article_slug: opts.article_slug,
      article_title: opts.article_title,
      category: `${opts.category}:${source}`,
      target_url: opts.target_url,
      page_url: window.location.href,
    }),
    keepalive: true,
  }).catch(() => {});
}
