export type SeverityLevel = "Critical" | "High" | "Moderate" | "Low";
export type ConfidenceLevel = "High" | "Moderate" | "Low";
export type EpistemicStage =
  | "existing_risk"
  | "developing_trend"
  | "speculative_scenario";

export type AudienceType =
  | "individuals"
  | "students"
  | "businesses"
  | "educational_institutions"
  | "urban_communities";

export interface EvidenceItem {
  label: string;
  source_type:
    | "observed_incident"
    | "institutional_report"
    | "technical_benchmark"
    | "illustrative_synthesis";
  summary: string;
  verified_present_day: boolean;
}

export interface ScoreBreakdown {
  composite_score: number;
  likelihood_score: number;
  impact_score: number;
  confidence_score: number;
  severity_band: SeverityLevel;
  confidence_label: ConfidenceLevel;
  formula: string;
  methodology_note: string;
}

export interface PreparednessByAudience {
  individuals: string[];
  students: string[];
  businesses: string[];
  educational_institutions: string[];
  urban_communities: string[];
}

export interface RiskItem {
  id: string;
  title: string;
  short_teaser: string;
  description: string;
  category: string;
  category_name: string;
  emergence_year: number;
  emergence_window: string;
  epistemic_stage: EpistemicStage;
  likelihood_score: number;
  likelihood_label: string;
  impact_score: number;
  impact_severity: SeverityLevel;
  confidence_score: number;
  confidence_level: ConfidenceLevel;
  composite_score: number;
  verified_evidence_summary: string;
  potential_future_scenario: string;
  uncertainty_and_limitations: string;
  evidence_and_references: EvidenceItem[];
  affected_population: string[];
  early_warning_indicators: string[];
  recommended_mitigation_steps: string[];
  preparedness_by_audience: PreparednessByAudience;
  is_illustrative_demo: boolean;
}

export interface CategorySummary {
  slug: string;
  name: string;
  short_name: string;
  accent: string;
  summary: string;
  radar_angle: number;
  risk_count: number;
  high_impact_count: number;
  average_composite_score: number;
  top_risk_id: string;
  top_risk_title: string;
  top_risk_teaser: string;
}

export interface RiskListResponse {
  total: number;
  is_illustrative_demo: boolean;
  disclaimer: string;
  items: RiskItem[];
}

export interface RiskDetailResponse {
  risk: RiskItem;
  score_breakdown: ScoreBreakdown;
}

export interface TimelineYearGroup {
  year: number;
  stage_counts: Record<string, number>;
  risks: RiskItem[];
}

export interface TimelineResponse {
  years: TimelineYearGroup[];
  epistemic_legend: Record<string, string>;
}

export interface AnalyzeResponse {
  risk_id: string;
  risk_title: string;
  mode: "live_ai" | "demo";
  provider_label: string;
  notice: string;
  root_causes: string[];
  development_pathways: string[];
  potential_consequences: string[];
  affected_groups: string[];
  early_warning_indicators: string[];
  prevention_strategies: string[];
  uncertainty_and_evidence_gaps: string;
  score_breakdown: ScoreBreakdown;
}

export interface ScenarioBranch {
  name: "Optimistic" | "Most Plausible" | "High-Impact Adverse";
  summary: string;
  key_drivers: string[];
  assumptions: string[];
  uncertainty_bounds: string;
  projected_severity: string;
}

export interface ScenarioResponse {
  risk_id: string;
  risk_title: string;
  target_year: number;
  mode: "live_ai" | "demo";
  provider_label: string;
  notice: string;
  scenarios: ScenarioBranch[];
}

export interface ChatTurn {
  role: "user" | "assistant";
  content: string;
}

export interface ChatResponse {
  risk_id: string;
  risk_title: string;
  mode: "live_ai" | "demo";
  provider_label: string;
  notice: string;
  answer: string;
  grounded_facts_used: string[];
  uncertainty_statement: string;
  missing_evidence: string[];
}

export interface DashboardSummaryResponse {
  total_risks: number;
  high_impact_risks: number;
  critical_risks: number;
  average_composite_score: number;
  ai_mode: "live_ai" | "demo";
  ai_provider_label: string;
  category_distribution: {
    slug: string;
    name: string;
    count: number;
    high_or_critical_count: number;
    average_score: number;
  }[];
  severity_distribution: Record<string, number>;
  timeline_distribution: {
    year: number;
    count: number;
    existing_risk: number;
    developing_trend: number;
    speculative_scenario: number;
  }[];
  recently_explored_defaults: string[];
  data_notice: string;
}

export interface PreparednessRecommendation {
  risk_id: string;
  risk_title: string;
  category: string;
  category_name: string;
  emergence_window: string;
  impact_severity: SeverityLevel;
  composite_score: number;
  steps: string[];
}

export interface PreparednessGuideResponse {
  audience: AudienceType;
  category?: string | null;
  disclaimer: string;
  recommendations: PreparednessRecommendation[];
}

export interface HealthResponse {
  status: string;
  service: string;
  environment: string;
  ai_mode: "live_ai" | "demo";
  ai_provider: string;
  total_risks_loaded: number;
}
