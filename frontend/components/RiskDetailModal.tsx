"use client";

import React, { useEffect } from "react";
import Link from "next/link";
import {
  AlertCircle,
  CheckCircle2,
  Clock,
  FileSearch,
  Scale,
  ShieldAlert,
  Sparkles,
  Users,
  X,
} from "lucide-react";
import { computeClientScore } from "@/lib/scoring";
import type { RiskItem } from "@/types/risk";
import {
  ConfidenceBadge,
  DemoDataBadge,
  EpistemicBadge,
  SeverityBadge,
} from "./EpistemicBadges";

interface RiskDetailModalProps {
  risk: RiskItem | null;
  onClose: () => void;
}

export function RiskDetailModal({ risk, onClose }: RiskDetailModalProps) {
  useEffect(() => {
    if (!risk) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [risk, onClose]);

  if (!risk) return null;

  const score = computeClientScore(
    risk.likelihood_score,
    risk.impact_score,
    risk.confidence_score
  );

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/75 p-4 backdrop-blur-sm"
      role="dialog"
      aria-modal="true"
      aria-labelledby="risk-modal-title"
      onClick={onClose}
    >
      <div
        className="glass-panel max-h-[90vh] w-full max-w-3xl overflow-y-auto rounded-3xl p-6 sm:p-8"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-start justify-between gap-4">
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-xs font-semibold uppercase tracking-wider text-cyan-300">
                {risk.category_name}
              </span>
              <DemoDataBadge />
            </div>
            <h2
              id="risk-modal-title"
              className="font-display mt-2 text-2xl font-bold text-white"
            >
              {risk.title}
            </h2>
          </div>

          <button
            type="button"
            onClick={onClose}
            aria-label="Close briefing"
            className="rounded-xl border border-slate-700 bg-slate-900/80 p-2 text-slate-300 hover:border-cyan-400/40 hover:text-white"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="mt-4 flex flex-wrap gap-2">
          <SeverityBadge severity={risk.impact_severity} />
          <ConfidenceBadge
            level={risk.confidence_level}
            score={risk.confidence_score}
          />
          <EpistemicBadge stage={risk.epistemic_stage} />
          <span className="inline-flex items-center gap-1 rounded-full border border-slate-700 bg-slate-900/70 px-2.5 py-0.5 text-xs text-slate-300">
            <Clock className="h-3 w-3 text-cyan-400" />
            {risk.emergence_window}
          </span>
        </div>

        <p className="mt-4 text-sm leading-relaxed text-slate-200">
          {risk.description}
        </p>

        {/* Transparent Scoring Box */}
        <div className="mt-5 rounded-2xl border border-cyan-400/25 bg-slate-950/75 p-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-cyan-300">
              <Scale className="h-4 w-4" />
              Transparent Risk Score
            </div>
            <span className="font-display text-lg font-bold text-white">
              {score.composite_score} / 100
            </span>
          </div>
          <p className="mt-2 font-mono text-[11px] text-cyan-200/90">
            {score.formula}
          </p>
          <p className="mt-1.5 text-xs text-slate-400">{score.methodology_note}</p>
        </div>

        {/* Epistemic separation */}
        <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">
          <div className="rounded-2xl border border-emerald-400/25 bg-emerald-950/15 p-4">
            <h3 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-emerald-300">
              <CheckCircle2 className="h-4 w-4" />
              Verified Present-Day Evidence
            </h3>
            <p className="mt-2 text-xs leading-relaxed text-slate-200">
              {risk.verified_evidence_summary}
            </p>
          </div>

          <div className="rounded-2xl border border-violet-400/25 bg-violet-950/15 p-4">
            <h3 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-violet-300">
              <Sparkles className="h-4 w-4" />
              Potential Future Scenario
            </h3>
            <p className="mt-2 text-xs leading-relaxed text-slate-200">
              {risk.potential_future_scenario}
            </p>
          </div>
        </div>

        {/* Uncertainty & Limitations */}
        <div className="mt-4 rounded-2xl border border-amber-400/25 bg-amber-950/15 p-4">
          <h3 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-amber-300">
            <AlertCircle className="h-4 w-4" />
            Uncertainty & Limitations
          </h3>
          <p className="mt-1.5 text-xs leading-relaxed text-amber-100/90">
            {risk.uncertainty_and_limitations}
          </p>
        </div>

        {/* Evidence References */}
        <div className="mt-5">
          <h3 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-300">
            <FileSearch className="h-4 w-4 text-cyan-400" />
            Evidence & Reference Items
          </h3>
          <div className="mt-2.5 space-y-2">
            {risk.evidence_and_references.map((ev, i) => (
              <div
                key={i}
                className="rounded-xl border border-slate-800 bg-slate-950/60 p-3 text-xs"
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="font-semibold text-slate-100">{ev.label}</span>
                  <span
                    className={`rounded-full border px-2 py-0.5 text-[10px] font-medium ${
                      ev.verified_present_day
                        ? "border-emerald-400/30 bg-emerald-500/10 text-emerald-300"
                        : "border-violet-400/30 bg-violet-500/10 text-violet-300"
                    }`}
                  >
                    {ev.verified_present_day
                      ? "Verified Present-Day"
                      : "Illustrative Synthesis"}
                  </span>
                </div>
                <p className="mt-1 text-slate-400">{ev.summary}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Affected & Early Warnings & Mitigations */}
        <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">
          <div className="rounded-2xl border border-slate-800 bg-slate-950/55 p-4">
            <h3 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-200">
              <Users className="h-4 w-4 text-cyan-400" />
              Affected Populations
            </h3>
            <ul className="mt-2 list-disc space-y-1 pl-4 text-xs text-slate-300">
              {risk.affected_population.map((pop, i) => (
                <li key={i}>{pop}</li>
              ))}
            </ul>

            <h3 className="mt-4 flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-200">
              <ShieldAlert className="h-4 w-4 text-amber-400" />
              Early Warning Indicators
            </h3>
            <ul className="mt-2 list-disc space-y-1 pl-4 text-xs text-slate-300">
              {risk.early_warning_indicators.map((ind, i) => (
                <li key={i}>{ind}</li>
              ))}
            </ul>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-950/55 p-4">
            <h3 className="text-xs font-semibold uppercase tracking-wider text-cyan-300">
              Recommended Mitigation Steps
            </h3>
            <ul className="mt-2 space-y-2 text-xs text-slate-200">
              {risk.recommended_mitigation_steps.map((step, i) => (
                <li key={i} className="flex items-start gap-2">
                  <span className="mt-0.5 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-cyan-500/20 text-[10px] font-bold text-cyan-300">
                    {i + 1}
                  </span>
                  <span>{step}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Action Footer */}
        <div className="mt-6 flex flex-wrap justify-end gap-3 border-t border-slate-800 pt-4">
          <Link
            href={`/preparedness?category=${encodeURIComponent(risk.category)}`}
            className="rounded-xl border border-slate-700 bg-slate-900 px-4 py-2 text-xs font-medium text-slate-200 hover:border-cyan-400/40"
          >
            Role-Based Preparedness
          </Link>
          <Link
            href={`/intelligence?riskId=${encodeURIComponent(risk.id)}`}
            className="inline-flex items-center gap-1.5 rounded-xl bg-gradient-to-r from-cyan-400 to-violet-500 px-4 py-2 text-xs font-semibold text-slate-950"
          >
            <Sparkles className="h-3.5 w-3.5" />
            Open in AI Workbench
          </Link>
        </div>
      </div>
    </div>
  );
}
