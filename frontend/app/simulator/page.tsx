"use client";

import React, { useState } from "react";
import { FlaskConical, TrendingDown, TrendingUp } from "lucide-react";
import { api } from "@/lib/api";

const initial = {
  rainfall_change: -18,
  population_growth: 8,
  demand_growth: 12,
  supply_disruption: 10,
  conservation: 12,
  inspections: 60,
};

export default function FutureSimPage() {
  const [inputs, setInputs] = useState(initial);
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  async function run() {
    setLoading(true);
    try {
      setResult(await api.runFutureSimulation(inputs));
    } finally {
      setLoading(false);
    }
  }

  const controls: Array<[keyof typeof initial, string, number, number]> = [
    ["rainfall_change", "Rainfall change", -50, 50],
    ["population_growth", "Population growth", 0, 30],
    ["demand_growth", "Demand growth", -20, 50],
    ["supply_disruption", "Supply disruption", 0, 60],
    ["conservation", "Conservation intervention", 0, 40],
    ["inspections", "Inspection coverage", 0, 100],
  ];

  return (
    <main className="mx-auto max-w-[1440px] px-4 py-8 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <div className="section-kicker"><FlaskConical className="h-4 w-4" /> AquaPulse FutureSim</div>
          <h1 className="mt-2 font-display text-3xl font-bold text-white">Future water resilience simulator</h1>
          <p className="mt-2 max-w-2xl text-xs leading-5 text-slate-500">
            Compare three plausible planning scenarios for 2031 using adjustable demonstration assumptions.
            This is a transparent calculation, not a real-world forecast.
          </p>
        </div>
        <button onClick={run} disabled={loading} className="primary-button">
          {loading ? "Calculating..." : "Run simulation"}
        </button>
      </div>

      <section className="mt-6 grid gap-4 lg:grid-cols-[310px_1fr]">
        <aside className="dashboard-card p-5">
          <h2 className="font-bold text-white">Simulated inputs</h2>
          <div className="mt-5 space-y-5">
            {controls.map(([key, label, min, max]) => (
              <label key={key} className="block">
                <div className="mb-2 flex justify-between text-xs">
                  <span className="text-slate-400">{label}</span>
                  <b className="text-cyan-300">{inputs[key]}%</b>
                </div>
                <input
                  className="w-full accent-cyan-300"
                  type="range"
                  min={min}
                  max={max}
                  value={inputs[key]}
                  onChange={(event) => setInputs((current) => ({ ...current, [key]: Number(event.target.value) }))}
                />
              </label>
            ))}
          </div>
        </aside>

        <div>
          {!result ? (
            <div className="dashboard-card flex min-h-[420px] items-center justify-center p-8 text-center">
              <div>
                <FlaskConical className="mx-auto h-8 w-8 text-cyan-300" />
                <h2 className="mt-4 font-display text-xl font-bold text-white">Ready to compare futures</h2>
                <p className="mt-2 text-sm text-slate-500">Run the simulator to calculate baseline, stress, and resilient outcomes.</p>
              </div>
            </div>
          ) : (
            <>
              <div className="grid gap-3 md:grid-cols-3">
                {(["baseline", "stress", "resilient"] as const).map((key) => {
                  const item = result.scenarios[key];
                  const tone = key === "resilient" ? "border-emerald-400/20" : key === "stress" ? "border-rose-400/20" : "border-cyan-400/20";
                  return (
                    <article key={key} className={`dashboard-card border ${tone} p-5`}>
                      <p className="text-xs font-bold uppercase tracking-wider text-slate-400">{item.name}</p>
                      <p className="mt-4 metric-value">{item.stress_score}<span className="text-sm text-slate-500"> / 100</span></p>
                      <p className={`mt-1 text-xs ${key === "resilient" ? "text-emerald-300" : key === "stress" ? "text-rose-300" : "text-cyan-300"}`}>{item.classification} stress</p>
                      <div className="mt-5 space-y-2 text-xs text-slate-400">
                        <div className="flex justify-between"><span>Projected demand</span><b className="text-white">{item.projected_demand} ML</b></div>
                        <div className="flex justify-between"><span>Available supply</span><b className="text-white">{item.available_supply} ML</b></div>
                        <div className="flex justify-between"><span>Supply-demand gap</span><b className={item.gap > 0 ? "text-rose-300" : "text-emerald-300"}>{item.gap > 0 ? "+" : ""}{item.gap} ML</b></div>
                        {key === "resilient" && <div className="flex justify-between"><span>Estimated savings</span><b className="text-emerald-300">{item.estimated_savings} ML</b></div>}
                      </div>
                    </article>
                  );
                })}
              </div>

              <div className="dashboard-card mt-4 grid gap-4 p-5 sm:grid-cols-3">
                <div><TrendingUp className="h-4 w-4 text-rose-300" /><p className="mt-2 text-xs text-slate-500">Stress risk reduction</p><p className="mt-1 text-xl font-bold text-white">{result.comparison.stress_vs_resilient_risk} pts</p></div>
                <div><TrendingDown className="h-4 w-4 text-emerald-300" /><p className="mt-2 text-xs text-slate-500">Projected demand difference</p><p className="mt-1 text-xl font-bold text-white">{result.comparison.stress_vs_resilient_demand} ML</p></div>
                <div><TrendingDown className="h-4 w-4 text-cyan-300" /><p className="mt-2 text-xs text-slate-500">Potential supply gap reduction</p><p className="mt-1 text-xl font-bold text-white">{result.comparison.stress_vs_resilient_gap} ML</p></div>
              </div>
              <p className="mt-3 text-[11px] leading-5 text-slate-500">{result.formula_notice}</p>
            </>
          )}
        </div>
      </section>
    </main>
  );
}
