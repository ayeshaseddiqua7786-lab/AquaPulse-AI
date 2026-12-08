"use client";

import Link from "next/link";
import { ArrowRight, BookOpen, ShieldCheck, Users } from "lucide-react";

export default function ResearchPage() {
  return (
    <main className="mx-auto max-w-[1440px] px-4 py-8 sm:px-6">
      <div className="section-kicker"><BookOpen className="h-4 w-4" /> Challenge alignment</div>
      <h1 className="mt-2 font-display text-3xl font-bold text-white">Future Problem Research</h1>
      <p className="mt-3 max-w-3xl text-sm leading-7 text-slate-400">
        AquaPulse focuses on the possibility that urban growth, rainfall variability, groundwater pressure,
        infrastructure losses, and fragmented planning could compound water insecurity by 2031.
        The platform makes conditional planning assumptions visible rather than presenting a guaranteed crisis.
      </p>

      <section className="mt-6 grid gap-4 md:grid-cols-2">
        {[
          ["Future problem", "Supply-demand imbalances may become harder to anticipate as demand rises and climate, infrastructure, and distribution conditions vary across neighborhoods."],
          ["People affected", "Residents, vulnerable communities, municipal authorities, distribution teams, infrastructure operators, planners, and future generations."],
          ["Existing gaps", "Current systems can remain fragmented or reactive, with limited neighborhood foresight, explainability, and intervention comparison."],
          ["Our differentiation", "A unified neighborhood workflow connects environmental context, demand/supply estimates, risk explanations, anomaly priority, reporting, and FutureSim."],
        ].map(([title, text]) => (
          <article key={title} className="dashboard-card p-5">
            <h2 className="font-bold text-cyan-200">{title}</h2>
            <p className="mt-2 text-xs leading-6 text-slate-400">{text}</p>
          </article>
        ))}
      </section>

      <section className="dashboard-card mt-4 p-5">
        <h2 className="font-bold text-white">Evidence</h2>
        <div className="mt-4 grid gap-3 md:grid-cols-2">
          {[
            ["UN — Water", "https://www.un.org/en/global-issues/water", "Global water access, stress, sustainability, and growing demand context."],
            ["IPCC AR6", "https://www.ipcc.ch/report/ar6/syr/", "Climate variability and water-related risks, measured evidence versus projections."],
            ["World Bank", "https://www.worldbank.org/en/topic/waterresourcesmanagement", "Urban water infrastructure and resilience-management context."],
            ["India-WRIS", "https://indiawris.gov.in/wris/", "Potential India-specific hydrology and water-resource integration source."],
            ["Central Ground Water Board", "https://cgwb.gov.in/", "Official groundwater monitoring source to connect when authorized."],
            ["UN-Water / SDG 6", "https://www.unwater.org/", "Water supply, sanitation, and measurement programs."],
          ].map(([name, url, evidence]) => (
            <a key={name} href={url} target="_blank" rel="noreferrer" className="rounded-lg border border-white/[0.07] p-4 hover:border-cyan-300/30">
              <b className="text-sm text-cyan-200">{name}</b>
              <p className="mt-2 text-xs leading-5 text-slate-400">{evidence}</p>
            </a>
          ))}
        </div>
      </section>

      <div className="mt-5 flex flex-wrap gap-3">
        <Link href="/presentation" className="primary-button"><ShieldCheck className="h-4 w-4" /> Judge presentation <ArrowRight className="h-4 w-4" /></Link>
        <Link href="/nearby" className="secondary-button"><Users className="h-4 w-4" /> Explore nearby intelligence</Link>
      </div>
    </main>
  );
}
