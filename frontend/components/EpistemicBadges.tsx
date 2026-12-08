import React from "react";
import { EPISTEMIC_LABELS, SEVERITY_STYLES } from "@/lib/constants";
import type { ConfidenceLevel, EpistemicStage, SeverityLevel } from "@/types/risk";

export function SeverityBadge({ severity }: { severity: SeverityLevel }) {
  return (
    <span
      className={`inline-flex items-center gap-1 rounded-full border px-2.5 py-0.5 text-xs font-medium ${SEVERITY_STYLES[severity]}`}
    >
      <span className="h-1.5 w-1.5 rounded-full bg-current" />
      {severity} Impact
    </span>
  );
}

export function ConfidenceBadge({
  level,
  score,
}: {
  level: ConfidenceLevel;
  score?: number;
}) {
  const cls =
    level === "High"
      ? "bg-emerald-500/10 text-emerald-300 border-emerald-400/30"
      : level === "Moderate"
        ? "bg-sky-500/10 text-sky-300 border-sky-400/30"
        : "bg-violet-500/10 text-violet-300 border-violet-400/30";
  return (
    <span
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-medium ${cls}`}
    >
      Confidence: {level}
      {typeof score === "number" ? ` (${score}%)` : ""}
    </span>
  );
}

export function EpistemicBadge({ stage }: { stage: EpistemicStage }) {
  const meta = EPISTEMIC_LABELS[stage];
  return (
    <span
      title={meta.description}
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-medium ${meta.badgeClass}`}
    >
      {meta.label}
    </span>
  );
}

export function DemoDataBadge() {
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-slate-600/60 bg-slate-800/70 px-2.5 py-0.5 text-[11px] font-medium text-slate-300">
      <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
      Illustrative Demo Scenario
    </span>
  );
}
