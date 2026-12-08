"use client";

import Link from "next/link";
import { ArrowRight, CheckCircle2, Presentation } from "lucide-react";

const sections = [
  ["1", "Future Problem", "Why urban water resilience could become more significant by 2031"],
  ["2", "Evidence", "UN, IPCC, World Bank, India-WRIS, and CGWB source categories"],
  ["3", "Affected Stakeholders", "Residents, utilities, operators, planners, and future generations"],
  ["4", "Existing Gaps", "Fragmented data, limited foresight, delayed anomaly review, and weak scenario comparison"],
  ["5", "Our Innovation", "Neighborhood-level predictive-resilience and preventive decision workflow"],
  ["6", "Live Demonstration", "GPS context, explanations, anomaly priority, reports, and FutureSim"],
  ["7", "Technical Implementation", "Next.js, FastAPI, SQLite, external model context, and deterministic fallback"],
  ["8", "Future Impact", "Potential intervention prioritization and transparent estimated/simulated benefits"],
];

export default function PresentationPage() {
  return (
    <main className="mx-auto max-w-[1440px] px-4 py-8 sm:px-6">
      <div className="section-kicker"><Presentation className="h-4 w-4" /> Judge mode</div>
      <h1 className="mt-2 font-display text-3xl font-bold text-white">AquaPulse AI presentation</h1>
      <p className="mt-2 text-xs text-slate-500">Follow this sequence for a 3–5 minute challenge demonstration.</p>

      <section className="mt-6 grid gap-3 md:grid-cols-2">
        {sections.map(([number, title, text]) => (
          <article key={number} className="dashboard-card p-5">
            <div className="flex items-start gap-3">
              <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-cyan-300/20 bg-cyan-300/10 text-xs font-bold text-cyan-300">{number}</span>
              <div>
                <h2 className="font-bold text-white">{title}</h2>
                <p className="mt-1 text-xs leading-6 text-slate-400">{text}</p>
              </div>
            </div>
          </article>
        ))}
      </section>

      <section className="dashboard-card mt-4 p-5">
        <h2 className="font-bold text-white">Live 3-minute demo</h2>
        <ol className="mt-4 space-y-3 text-xs leading-6 text-slate-400">
          <li className="flex gap-2"><CheckCircle2 className="mt-1 h-4 w-4 shrink-0 text-emerald-400" /> State the future problem and that AquaPulse uses labeled simulation values.</li>
          <li className="flex gap-2"><CheckCircle2 className="mt-1 h-4 w-4 shrink-0 text-emerald-400" /> Use Nearby to demonstrate GPS permission, fallback coordinates, weather context, and unavailable local supply data.</li>
          <li className="flex gap-2"><CheckCircle2 className="mt-1 h-4 w-4 shrink-0 text-emerald-400" /> Run FutureSim under stress and resilient assumptions; compare gap and risk.</li>
          <li className="flex gap-2"><CheckCircle2 className="mt-1 h-4 w-4 shrink-0 text-emerald-400" /> Submit a report, explain SQLite persistence, and close with external data requirements.</li>
        </ol>
      </section>

      <div className="mt-5 flex gap-3">
        <Link href="/nearby" className="primary-button">Start live demo <ArrowRight className="h-4 w-4" /></Link>
        <Link href="/research" className="secondary-button">Review evidence</Link>
      </div>
    </main>
  );
}
