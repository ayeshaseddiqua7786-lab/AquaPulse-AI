"use client";

import React, { useState } from "react";
import { Bot, Send } from "lucide-react";
import { api } from "@/lib/api";

type Message = {
  role: "user" | "assistant";
  text: string;
  notice?: string;
};

export default function AssistantPage() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      text: "Ask about neighborhood stress, inspection priorities, risk factors, or demand-reduction actions.",
    },
  ]);
  const [question, setQuestion] = useState("");
  const [busy, setBusy] = useState(false);

  async function send(event: React.FormEvent) {
    event.preventDefault();
    if (!question.trim() || busy) return;

    const submittedQuestion = question.trim();
    const history = messages.slice(1).map(({ role, text }) => ({
      role,
      content: text,
    }));
    setQuestion("");
    setMessages((current) => [
      ...current,
      { role: "user", text: submittedQuestion },
    ]);
    setBusy(true);

    try {
      const response = await api.chat(submittedQuestion, history);
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          text: response.answer,
          notice:
            response.mode === "deterministic_fallback"
              ? response.notice
              : undefined,
        },
      ]);
    } catch (error) {
      const detail =
        error instanceof Error ? error.message : "Unexpected request failure.";
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          text: `I couldn't reach the AquaPulse assistant. ${detail}`,
        },
      ]);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="mx-auto max-w-5xl px-4 py-8 sm:px-6">
      <div className="section-kicker">AquaPulse intelligence</div>
      <h1 className="mt-2 font-display text-3xl font-bold text-white">
        AI water assistant
      </h1>
      <p className="mt-2 text-xs text-slate-500">
        Context-aware AI with a transparent fallback using the platform&apos;s
        demonstration data.
      </p>
      <section className="dashboard-card mt-6 flex min-h-[520px] flex-col">
        <div className="flex-1 space-y-4 p-5">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex ${
                message.role === "user" ? "justify-end" : "justify-start"
              }`}
            >
              <div
                className={`max-w-[80%] rounded-xl border px-4 py-3 text-sm leading-6 ${
                  message.role === "user"
                    ? "border-cyan-400/20 bg-cyan-400/10 text-cyan-50"
                    : "border-white/[0.08] bg-white/[0.03] text-slate-300"
                }`}
              >
                {message.role === "assistant" && (
                  <Bot className="mb-2 h-4 w-4 text-cyan-300" />
                )}
                {message.text}
                {message.notice && (
                  <p className="mt-2 border-t border-white/[0.08] pt-2 text-xs text-slate-400">
                    {message.notice}
                  </p>
                )}
              </div>
            </div>
          ))}
          {busy && (
            <p className="text-xs text-slate-500">
              Analyzing application data…
            </p>
          )}
        </div>
        <form
          onSubmit={send}
          className="flex gap-2 border-t border-white/[0.07] p-3"
        >
          <input
            className="control-input"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Which neighborhood has the highest predicted stress?"
          />
          <button
            className="primary-button px-3"
            aria-label="Send"
            disabled={busy}
          >
            <Send className="h-4 w-4" />
          </button>
        </form>
      </section>
    </main>
  );
}
