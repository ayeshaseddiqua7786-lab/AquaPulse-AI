"use client";

import React, { useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import {
  ArrowUpRight,
  Briefcase,
  Building2,
  GraduationCap,
  HeartPulse,
  Leaf,
  ShieldAlert,
  Sparkles,
} from "lucide-react";
import { CATEGORY_UI } from "@/lib/constants";
import type { CategorySummary } from "@/types/risk";

const CATEGORY_ICONS: Record<string, React.ComponentType<{ className?: string }>> = {
  "digital-safety": ShieldAlert,
  climate: Leaf,
  "future-of-work": Briefcase,
  healthcare: HeartPulse,
  education: GraduationCap,
  "smart-cities": Building2,
};

interface InteractiveRadarProps {
  categories: CategorySummary[];
}

export function InteractiveRadar({ categories }: InteractiveRadarProps) {
  const router = useRouter();
  const [hoveredSlug, setHoveredSlug] = useState<string | null>(
    categories[0]?.slug ?? null
  );
  const [zoomingSlug, setZoomingSlug] = useState<string | null>(null);

  const activeCategory = useMemo(
    () => categories.find((c) => c.slug === hoveredSlug) ?? categories[0] ?? null,
    [categories, hoveredSlug]
  );

  const handleSelectNode = (slug: string) => {
    setZoomingSlug(slug);
    setTimeout(() => {
      router.push(`/modules/${slug}`);
    }, 280);
  };

  return (
    <div className="grid grid-cols-1 items-center gap-8 lg:grid-cols-12">
      {/* Radar Visualization */}
      <div className="relative mx-auto w-full max-w-[520px] lg:col-span-7">
        <motion.div
          animate={
            zoomingSlug
              ? { scale: 1.07, opacity: 0.75 }
              : { scale: 1, opacity: 1 }
          }
          transition={{ duration: 0.28, ease: "easeOut" }}
          className="glass-panel relative aspect-square w-full overflow-hidden rounded-full p-4"
        >
          {/* Ambient center glow */}
          <div className="pointer-events-none absolute inset-0 rounded-full bg-[radial-gradient(circle_at_center,rgba(34,211,238,0.14)_0%,rgba(167,139,250,0.06)_45%,transparent_72%)]" />

          {/* Sweeping radar beam */}
          <div
            className="animate-radar-sweep pointer-events-none absolute inset-0 rounded-full opacity-55"
            style={{
              background:
                "conic-gradient(from 0deg, rgba(34,211,238,0.22) 0deg, rgba(34,211,238,0.04) 42deg, transparent 78deg, transparent 360deg)",
            }}
          />

          {/* SVG rings and spokes */}
          <svg
            viewBox="0 0 400 400"
            className="pointer-events-none absolute inset-0 h-full w-full"
            aria-hidden="true"
          >
            {/* Concentric horizon rings */}
            <circle
              cx="200"
              cy="200"
              r="172"
              fill="none"
              stroke="rgba(56, 189, 248, 0.22)"
              strokeDasharray="4 6"
              strokeWidth="1"
            />
            <circle
              cx="200"
              cy="200"
              r="126"
              fill="none"
              stroke="rgba(167, 139, 250, 0.22)"
              strokeWidth="1"
            />
            <circle
              cx="200"
              cy="200"
              r="78"
              fill="none"
              stroke="rgba(34, 211, 238, 0.28)"
              strokeWidth="1"
            />
            <circle
              cx="200"
              cy="200"
              r="30"
              fill="rgba(34, 211, 238, 0.08)"
              stroke="rgba(34, 211, 238, 0.45)"
              strokeWidth="1.2"
            />

            {/* Ring horizon labels */}
            <text
              x="200"
              y="128"
              textAnchor="middle"
              fill="rgba(148, 163, 184, 0.72)"
              fontSize="9"
              letterSpacing="1.2"
            >
              2026 ACTIVE
            </text>
            <text
              x="200"
              y="80"
              textAnchor="middle"
              fill="rgba(167, 139, 250, 0.78)"
              fontSize="9"
              letterSpacing="1.2"
            >
              2028 DEVELOPING
            </text>
            <text
              x="200"
              y="34"
              textAnchor="middle"
              fill="rgba(34, 211, 238, 0.85)"
              fontSize="9"
              letterSpacing="1.4"
            >
              2031 HORIZON
            </text>

            {/* Radial spokes for each node */}
            {categories.map((cat) => {
              const rad = (cat.radar_angle * Math.PI) / 180;
              const radius = 136;
              const x2 = 200 + radius * Math.cos(rad);
              const y2 = 200 + radius * Math.sin(rad);
              const isSelected = activeCategory?.slug === cat.slug;
              const ui = CATEGORY_UI[cat.slug];
              return (
                <line
                  key={cat.slug}
                  x1="200"
                  y1="200"
                  x2={x2}
                  y2={y2}
                  stroke={isSelected ? ui?.accentHex || "#22d3ee" : "rgba(148,163,184,0.2)"}
                  strokeWidth={isSelected ? "2" : "1"}
                  strokeDasharray={isSelected ? undefined : "3 4"}
                />
              );
            })}
          </svg>

          {/* Center Core */}
          <div className="pointer-events-none absolute left-1/2 top-1/2 flex h-16 w-16 -translate-x-1/2 -translate-y-1/2 flex-col items-center justify-center rounded-full border border-cyan-400/50 bg-[#071127]/90 text-center shadow-[0_0_24px_rgba(34,211,238,0.45)]">
            <span className="font-display text-[11px] font-bold tracking-wider text-cyan-300">
              2031
            </span>
            <span className="text-[9px] uppercase tracking-widest text-slate-400">
              Radar
            </span>
          </div>

          {/* 6 Interactive Glowing Nodes */}
          {categories.map((cat) => {
            const rad = (cat.radar_angle * Math.PI) / 180;
            // Position percentage inside 400x400 coordinate frame
            const radiusPct = 34; // 136 / 400 * 100
            const leftPct = 50 + radiusPct * Math.cos(rad);
            const topPct = 50 + radiusPct * Math.sin(rad);
            const isHovered = activeCategory?.slug === cat.slug;
            const ui = CATEGORY_UI[cat.slug] || CATEGORY_UI["digital-safety"];
            const Icon = CATEGORY_ICONS[cat.slug] || ShieldAlert;

            return (
              <motion.button
                key={cat.slug}
                type="button"
                onMouseEnter={() => setHoveredSlug(cat.slug)}
                onFocus={() => setHoveredSlug(cat.slug)}
                onClick={() => handleSelectNode(cat.slug)}
                whileHover={{ scale: 1.09 }}
                whileTap={{ scale: 0.96 }}
                aria-label={`Explore ${cat.name} risk module (${cat.risk_count} scenarios)`}
                style={{
                  left: `${leftPct}%`,
                  top: `${topPct}%`,
                }}
                className={`group absolute -translate-x-1/2 -translate-y-1/2 focus:outline-none`}
              >
                <div
                  className={`relative flex flex-col items-center rounded-2xl border px-3 py-2 backdrop-blur-md transition-all duration-200 ${
                    isHovered
                      ? `bg-slate-900/95 ${ui.borderClass} ${ui.glowClass}`
                      : "border-slate-700/80 bg-slate-950/80 hover:border-cyan-400/50"
                  }`}
                >
                  <span
                    className={`mb-1 flex h-7 w-7 items-center justify-center rounded-lg border ${ui.badgeClass}`}
                  >
                    <Icon className="h-4 w-4" />
                  </span>
                  <span className="font-display whitespace-nowrap text-[11px] font-semibold text-slate-100 sm:text-xs">
                    {cat.short_name}
                  </span>
                  <span className="text-[10px] text-slate-400">
                    Avg {cat.average_composite_score}
                  </span>
                </div>
              </motion.button>
            );
          })}
        </motion.div>
      </div>

      {/* Live Node Teaser & Quick Action Card */}
      <div className="lg:col-span-5">
        <AnimatePresence mode="wait">
          {activeCategory ? (
            <motion.div
              key={activeCategory.slug}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -8 }}
              transition={{ duration: 0.2 }}
              className="glass-panel-violet rounded-3xl p-6 sm:p-7"
            >
              <div className="flex items-center justify-between gap-3">
                <span
                  className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-medium ${
                    CATEGORY_UI[activeCategory.slug]?.badgeClass ??
                    "border-cyan-400/30 bg-cyan-500/15 text-cyan-200"
                  }`}
                >
                  <Sparkles className="h-3.5 w-3.5" />
                  Active Radar Node
                </span>
                <span className="text-xs text-slate-400">
                  {activeCategory.risk_count} illustrative scenarios
                </span>
              </div>

              <h2 className="font-display mt-4 text-2xl font-bold text-white">
                {activeCategory.name}
              </h2>
              <p className="mt-2 text-sm leading-relaxed text-slate-300">
                {activeCategory.summary}
              </p>

              <div className="mt-5 grid grid-cols-2 gap-3">
                <div className="rounded-2xl border border-slate-700/70 bg-slate-950/60 p-3.5">
                  <span className="text-[11px] uppercase tracking-wider text-slate-400">
                    Avg Priority Score
                  </span>
                  <div className="font-display mt-1 text-2xl font-bold text-cyan-300">
                    {activeCategory.average_composite_score}
                    <span className="text-xs font-normal text-slate-400"> / 100</span>
                  </div>
                </div>
                <div className="rounded-2xl border border-slate-700/70 bg-slate-950/60 p-3.5">
                  <span className="text-[11px] uppercase tracking-wider text-slate-400">
                    High / Critical Risks
                  </span>
                  <div className="font-display mt-1 text-2xl font-bold text-violet-300">
                    {activeCategory.high_impact_count}
                    <span className="text-xs font-normal text-slate-400">
                      {" "}
                      of {activeCategory.risk_count}
                    </span>
                  </div>
                </div>
              </div>

              <div className="mt-5 rounded-2xl border border-cyan-400/20 bg-cyan-950/20 p-4">
                <span className="text-[11px] font-semibold uppercase tracking-wider text-cyan-300">
                  Top Priority Signal
                </span>
                <p className="mt-1 font-display text-sm font-semibold text-white">
                  {activeCategory.top_risk_title}
                </p>
                <p className="mt-1 text-xs leading-relaxed text-slate-300">
                  {activeCategory.top_risk_teaser}
                </p>
              </div>

              <div className="mt-6 flex flex-wrap gap-3">
                <button
                  type="button"
                  onClick={() => handleSelectNode(activeCategory.slug)}
                  className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-cyan-400 to-violet-500 px-4 py-2.5 text-sm font-semibold text-slate-950 transition hover:brightness-110"
                >
                  Open {activeCategory.short_name} Module
                  <ArrowUpRight className="h-4 w-4" />
                </button>
                <button
                  type="button"
                  onClick={() =>
                    router.push(
                      `/intelligence?riskId=${encodeURIComponent(activeCategory.top_risk_id)}`
                    )
                  }
                  className="inline-flex items-center gap-2 rounded-xl border border-cyan-400/35 bg-slate-900/70 px-4 py-2.5 text-sm font-medium text-cyan-200 transition hover:bg-slate-800"
                >
                  Analyze Top Risk
                </button>
              </div>
            </motion.div>
          ) : null}
        </AnimatePresence>
      </div>
    </div>
  );
}
