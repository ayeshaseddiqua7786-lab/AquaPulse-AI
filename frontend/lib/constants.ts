import type { AudienceType, EpistemicStage, SeverityLevel } from "@/types/risk";

export interface CategoryMetaUI {
  slug: string;
  name: string;
  shortName: string;
  accentHex: string;
  glowClass: string;
  borderClass: string;
  badgeClass: string;
  textClass: string;
}

export const CATEGORY_UI: Record<string, CategoryMetaUI> = {
  "digital-safety": {
    slug: "digital-safety",
    name: "Digital Safety",
    shortName: "Digital Safety",
    accentHex: "#22d3ee",
    glowClass: "shadow-[0_0_30px_-8px_rgba(34,211,238,0.45)]",
    borderClass: "border-cyan-400/35 hover:border-cyan-300/60",
    badgeClass: "bg-cyan-500/15 text-cyan-300 border-cyan-400/30",
    textClass: "text-cyan-300",
  },
  climate: {
    slug: "climate",
    name: "Climate & Environment",
    shortName: "Climate",
    accentHex: "#34d399",
    glowClass: "shadow-[0_0_30px_-8px_rgba(52,211,153,0.45)]",
    borderClass: "border-emerald-400/35 hover:border-emerald-300/60",
    badgeClass: "bg-emerald-500/15 text-emerald-300 border-emerald-400/30",
    textClass: "text-emerald-300",
  },
  "future-of-work": {
    slug: "future-of-work",
    name: "Future of Work",
    shortName: "Future of Work",
    accentHex: "#a78bfa",
    glowClass: "shadow-[0_0_30px_-8px_rgba(167,139,250,0.45)]",
    borderClass: "border-violet-400/35 hover:border-violet-300/60",
    badgeClass: "bg-violet-500/15 text-violet-300 border-violet-400/30",
    textClass: "text-violet-300",
  },
  healthcare: {
    slug: "healthcare",
    name: "Healthcare",
    shortName: "Healthcare",
    accentHex: "#fb7185",
    glowClass: "shadow-[0_0_30px_-8px_rgba(251,113,133,0.45)]",
    borderClass: "border-rose-400/35 hover:border-rose-300/60",
    badgeClass: "bg-rose-500/15 text-rose-300 border-rose-400/30",
    textClass: "text-rose-300",
  },
  education: {
    slug: "education",
    name: "Education",
    shortName: "Education",
    accentHex: "#fbbf24",
    glowClass: "shadow-[0_0_30px_-8px_rgba(251,191,36,0.45)]",
    borderClass: "border-amber-400/35 hover:border-amber-300/60",
    badgeClass: "bg-amber-500/15 text-amber-300 border-amber-400/30",
    textClass: "text-amber-300",
  },
  "smart-cities": {
    slug: "smart-cities",
    name: "Smart Cities",
    shortName: "Smart City",
    accentHex: "#38bdf8",
    glowClass: "shadow-[0_0_30px_-8px_rgba(56,189,248,0.45)]",
    borderClass: "border-sky-400/35 hover:border-sky-300/60",
    badgeClass: "bg-sky-500/15 text-sky-300 border-sky-400/30",
    textClass: "text-sky-300",
  },
};

export const SEVERITY_STYLES: Record<SeverityLevel, string> = {
  Critical: "bg-rose-500/15 text-rose-300 border-rose-400/40",
  High: "bg-amber-500/15 text-amber-300 border-amber-400/40",
  Moderate: "bg-cyan-500/15 text-cyan-300 border-cyan-400/40",
  Low: "bg-slate-500/15 text-slate-300 border-slate-400/40",
};

export const EPISTEMIC_LABELS: Record<
  EpistemicStage,
  { label: string; description: string; badgeClass: string }
> = {
  existing_risk: {
    label: "Existing Risk",
    description: "Observable present-day incidents or documented active exposures.",
    badgeClass: "bg-emerald-500/15 text-emerald-300 border-emerald-400/35",
  },
  developing_trend: {
    label: "Developing Trend",
    description: "Active trajectory scaling across sectors with partial empirical indicators.",
    badgeClass: "bg-cyan-500/15 text-cyan-300 border-cyan-400/35",
  },
  speculative_scenario: {
    label: "Speculative Scenario",
    description: "Exploratory 2028–2031 stress-test scenario with higher uncertainty.",
    badgeClass: "bg-violet-500/15 text-violet-300 border-violet-400/35",
  },
};

export const AUDIENCE_OPTIONS: {
  id: AudienceType;
  label: string;
  subtitle: string;
}[] = [
  {
    id: "individuals",
    label: "Individuals & Families",
    subtitle: "Personal safety, privacy, digital hygiene, and household resilience",
  },
  {
    id: "students",
    label: "Students & Learners",
    subtitle: "Academic integrity, durable skills, and verified research habits",
  },
  {
    id: "businesses",
    label: "Businesses & Teams",
    subtitle: "Security governance, workforce transitions, and vendor accountability",
  },
  {
    id: "educational_institutions",
    label: "Educational Institutions",
    subtitle: "Curriculum adaptation, assessment design, and equitable access",
  },
  {
    id: "urban_communities",
    label: "Urban Communities",
    subtitle: "Civic oversight, resilient grids, and shared local infrastructure",
  },
];

export const TIMELINE_YEARS = [2026, 2027, 2028, 2029, 2030, 2031] as const;
