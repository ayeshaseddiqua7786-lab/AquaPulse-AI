"use client";

import React from "react";
import Link from "next/link";
import { ArrowRight, Clock, Shield, Sparkles, Users } from "lucide-react";
import { CATEGORY_UI } from "@/lib/constants";
import type { RiskItem } from "@/types/risk";
import {
  ConfidenceBadge,
  DemoDataBadge,
  EpistemicBadge,
  SeverityBadge,
} from "./EpistemicBadges";

interface RiskCardProps {
  risk: RiskItem;
  onInspect?: (risk: RiskItem) => void;
}

export function RiskCard({ risk, onInspect }: RiskCardProps) {
  const catUi = CATEGORY_UI[risk.category] || CATEGORY_UI["digital-safety"];

  return (
    <article
      className={`glass-panel flex flex-col justify-between rounded-2xl p-5 transition duration-200 hover:-translate-y-0.5 ${catUi.borderClass}`}
    >
      <div>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <span
            className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-medium ${catUi.badgeClass}`}
          >
            {risk.category_name}
          </span>
          <DemoDataBadge />
        </div>

        <h3 className="font-display mt-3.5 text-lg font-bold text-white">
          {risk.title}
        </h3>
        <p className="mt-2 text-sm leading-relaxed text-slate-300">
          {risk.description}
        </p>

        {/* Badges */}
        <div className="mt-4 flex flex-wrap gap-2">
          <SeverityBadge severity={risk.impact_severity} />
          <ConfidenceBadge
            level={risk.confidence_level}
            score={risk.confidence_score}
          />
          <EpistemicBadge stage={risk.epistemic_stage} />
        </div>

        {/* Metrics grid */}
        <div className="mt-4 grid grid-cols-3 gap-2 rounded-xl border border-slate-800/90 bg-slate-950/60 p-3 text-center">
          <div>
            <div className="text-[11px] text-slate-400">Likelihood</div>
            <div className="font-display text-base font-bold text-cyan-300">
              {risk.likelihood_score}%
            </div>
          </div>
          <div>
            <div className="text-[11px] text-slate-400">Impact</div>
            <div className="font-display text-base font-bold text-violet-300">
              {risk.impact_score}/100
            </div>
          </div>
          <div>
            <div className="text-[11px] text-slate-400">Horizon</div>
            <div className="font-display flex items-center justify-center gap-1 text-xs font-semibold text-slate-100">
              <Clock className="h-3 w-3 text-cyan-400" />
              {risk.emergence_window}
            </div>
          </div>
        </div>

        {/* Epistemic separation snippet */}
        <div className="mt-4 space-y-2 rounded-xl border border-slate-800/80 bg-slate-950/50 p-3 text-xs">
          <p className="text-slate-300">
            <span className="font-semibold text-emerald-300">Present Evidence: </span>
            {risk.verified_evidence_summary}
          </p>
          <p className="text-slate-400">
            <span className="font-semibold text-violet-300">Affected: </span>
            {risk.affected_population.slice(0, 2).join(", ")}
            {risk.affected_population.length > 2 ? "..." : ""}
          </p>
          <p className="text-slate-400">
            <span className="font-semibold text-cyan-300">Key Mitigation: </span>
            {risk.recommended_mitigation_steps[0]}
          </p>
        </div>
      </div>

      {/* Actions */}
      <div className="mt-5 flex flex-wrap items-center gap-2 border-t border-slate-800/80 pt-4">
        {onInspect ? (
          <button
            type="button"
            onClick={() => onInspect(risk)}
            className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-xl border border-cyan-400/35 bg-cyan-500/15 px-3 py-2 text-xs font-semibold text-cyan-200 transition hover:bg-cyan-500/25"
          >
            <Shield className="h-3.5 w-3.5" />
            Full Briefing
          </button>
        ) : null}

        <Link
          href={`/intelligence?riskId=${encodeURIComponent(risk.id)}`}
          className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-xl bg-gradient-to-r from-cyan-400/90 to-violet-500/90 px-3 py-2 text-xs font-semibold text-slate-950 transition hover:brightness-110"
        >
          <Sparkles className="h-3.5 w-3.5" />
          AI Workbench
          <ArrowRight className="h-3.5 w-3.5" />
        </Link>

        <Link
          href={`/preparedness?category=${encodeURIComponent(risk.category)}`}
          className="inline-flex items-center justify-center gap-1 rounded-xl border border-slate-700 bg-slate-900/70 px-3 py-2 text-xs font-medium text-slate-300 transition hover:border-slate-500 hover:text-white"
          title="Open preparedness steps"
        >
          <Users className="h-3.5 w-3.5" />
          Prepare
        </Link>
      </div>
    </article>
  );
}
