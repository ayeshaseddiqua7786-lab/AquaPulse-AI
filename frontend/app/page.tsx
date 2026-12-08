"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import { Activity, ArrowRight, Bot, Droplets, MapPin, ShieldCheck, TrendingUp, Waves } from "lucide-react";
import { api } from "@/lib/api";

export default function HomePage() {
  const [overview, setOverview] = useState<any>(null);
  useEffect(() => { api.getOverview().then(setOverview).catch(() => null); }, []);

  return (
    <div>
      <section className="mx-auto grid max-w-7xl items-center gap-10 px-5 pb-16 pt-14 sm:px-8 lg:grid-cols-[1.08fr_.92fr] lg:pb-24 lg:pt-20">
        <div>
          <div className="eyebrow"><Activity className="h-3.5 w-3.5" /> Predictive water intelligence</div>
          <h1 className="mt-6 max-w-3xl font-display text-5xl font-bold leading-[1.02] tracking-tight text-white sm:text-6xl lg:text-7xl">
            Predict water stress.<br /><span className="text-cyan-300">Protect tomorrow.</span>
          </h1>
          <p className="mt-6 max-w-xl text-lg leading-8 text-slate-300">
            AquaPulse AI helps cities and communities anticipate shortages, detect suspected anomalies, and coordinate preventive action.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/overview" className="primary-button">Open intelligence dashboard <ArrowRight className="h-4 w-4" /></Link>
            <Link href="/map" className="secondary-button"><MapPin className="h-4 w-4" /> Explore risk map</Link>
            <Link href="/research" className="secondary-button"><ShieldCheck className="h-4 w-4" /> Challenge evidence</Link>
          </div>
          <div className="mt-8 flex flex-wrap gap-5 text-xs text-slate-400">
            <span className="inline-flex items-center gap-2"><ShieldCheck className="h-4 w-4 text-emerald-400" /> Demonstration mode</span>
            <span className="inline-flex items-center gap-2"><Droplets className="h-4 w-4 text-cyan-400" /> 5 sample neighborhoods</span>
          </div>
        </div>

        <div className="relative min-h-[420px] overflow-hidden rounded-[28px] border border-cyan-300/20 bg-[#07101f] p-5 shadow-[0_30px_80px_-35px_rgba(34,211,238,.35)]">
          <div className="absolute inset-0 water-grid" />
          <div className="relative flex items-start justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-[0.18em] text-slate-400">City resilience pulse</p>
              <p className="mt-2 font-display text-3xl font-bold text-white">{overview?.resilience_score ?? 61}<span className="text-base text-slate-400"> / 100</span></p>
            </div>
            <span className="rounded-full border border-amber-400/30 bg-amber-400/10 px-3 py-1 text-xs text-amber-200">Moderate stress</span>
          </div>
          <div className="pulse-map relative mx-auto mt-12 h-[250px] max-w-[420px]">
            {[["38%","27%","82","critical"],["70%","20%","67","high"],["53%","54%","54","moderate"],["23%","62%","74","high"],["78%","67%","31","low"]].map(([l,t,score,risk], i)=>(
              <div key={i} className={`map-node ${risk}`} style={{left:l,top:t}}><span>{score}</span></div>
            ))}
            <svg className="absolute inset-0 h-full w-full" viewBox="0 0 420 250" fill="none">
              <path d="M160 68C210 58 268 78 292 112C318 148 302 177 229 184C155 192 105 168 100 126C96 102 125 78 160 68Z" stroke="rgba(103,232,249,.28)" strokeWidth="1"/>
              <path d="M160 68C147 105 163 136 229 184M292 112C245 112 210 126 229 184M100 126C148 135 185 146 229 184" stroke="rgba(103,232,249,.16)" strokeWidth="1"/>
            </svg>
          </div>
        </div>
      </section>

      <section className="border-y border-white/5 bg-white/[0.025]">
        <div className="mx-auto grid max-w-7xl grid-cols-2 gap-px px-5 sm:grid-cols-4 sm:px-8">
          {[["18.4 ML","Riverside demand"],["82 / 100","Highest stress"],["3","Active anomalies"],["184.2 ML","Est. water saved"]].map(([v,l],i)=>(
            <div key={i} className="border-r border-white/5 px-3 py-7 text-center last:border-0"><div className="font-display text-2xl font-bold text-white">{v}</div><div className="mt-1 text-xs text-slate-400">{l}</div></div>
          ))}
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-5 py-20 sm:px-8">
        <div className="max-w-2xl"><div className="section-kicker">How it works</div><h2 className="mt-3 font-display text-4xl font-bold text-white">From signals to coordinated action.</h2></div>
        <div className="mt-10 grid gap-4 md:grid-cols-3">
          {[
            {icon:Activity,title:"Predict",text:"Forecast neighborhood demand and stress using consumption, rainfall, temperature, supply, and population indicators."},
            {icon:Waves,title:"Detect",text:"Surface suspected anomalies from adaptive baselines and low-demand consumption patterns."},
            {icon:Bot,title:"Coordinate",text:"Turn intelligence into location-specific recommendations, maintenance workflows, and resident reports."},
          ].map(({icon:Icon,title,text},i)=>(
            <article key={title} className="feature-card"><span className="feature-index">0{i+1}</span><Icon className="h-6 w-6 text-cyan-300"/><h3 className="mt-5 font-display text-xl font-bold text-white">{title}</h3><p className="mt-2 text-sm leading-6 text-slate-400">{text}</p></article>
          ))}
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-5 pb-20 sm:px-8">
        <div className="grid gap-6 lg:grid-cols-[.75fr_1.25fr]">
          <div>
            <div className="section-kicker">The 2031 planning challenge</div>
            <h2 className="mt-3 font-display text-3xl font-bold text-white">Growing cities need foresight, not only faster response.</h2>
            <p className="mt-4 text-sm leading-7 text-slate-400">
              Urban growth, rainfall variability, groundwater pressure, and uneven distribution can make water stress more serious for vulnerable neighborhoods. AquaPulse is planning support—not a claim that a crisis is inevitable.
            </p>
          </div>
          <div className="dashboard-card grid gap-px overflow-hidden sm:grid-cols-2">
            {[
              ["Who could be affected", "Residents, water-stressed communities, municipal authorities, distribution departments, infrastructure operators, environmental planners, and future generations."],
              ["Why existing approaches need support", "Management can remain reactive, with fragmented data, limited neighborhood forecasting, delayed anomaly investigation, and little scenario-based prioritization."],
              ["How AquaPulse helps", "It combines environmental indicators, demand forecasting, explainable stress estimates, suspected anomaly alerts, and intervention scenarios."],
              ["What judges can test", "Change rainfall, population, demand, and supply conditions in FutureSim, then compare baseline, stress, and resilient outcomes."],
            ].map(([title,text]) => (
              <article key={title} className="border border-white/[0.04] p-5">
                <h3 className="text-sm font-bold text-cyan-200">{title}</h3>
                <p className="mt-2 text-xs leading-6 text-slate-400">{text}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-5 pb-20 sm:px-8">
        <div className="cta-panel"><div><div className="section-kicker">Built for prevention</div><h2 className="mt-3 max-w-xl font-display text-3xl font-bold text-white">Move before scarcity becomes a crisis.</h2></div><Link href="/overview" className="primary-button">Launch AquaPulse <ArrowRight className="h-4 w-4"/></Link></div>
      </section>
    </div>
  );
}
