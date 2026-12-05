"use client";

import { openPoolFillChat } from "@/lib/client-constants";

export default function OpenChatButton({
  className = "btn btn-primary",
  children = "Ask Pool Fill AI Advisor",
  prompt,
}: {
  className?: string;
  children?: React.ReactNode;
  prompt?: string;
}) {
  return (
    <button
      type="button"
      onClick={() => openPoolFillChat(prompt)}
      className={className}
    >
      {children}
    </button>
  );
}
