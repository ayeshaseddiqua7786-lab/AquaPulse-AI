"""Pydantic schemas for Future Risk Radar 2031 API requests and responses."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class EvidenceItem(BaseModel):
    label: str
    source_type: Literal[
        "observed_incident",
        "institutional_report",
        "technical_benchmark",
        "illustrative_synthesis",
    ]
    summary: str
    verified_present_day: bool = True


class ScoreBreakdown(BaseModel):
    composite_score: float = Field(..., ge=0, le=100)
    likelihood_score: int = Field(..., ge=0, le=100)
    impact_score: int = Field(..., ge=0, le=100)
    confidence_score: int = Field(..., ge=0, le=100)
    severity_band: Literal["Critical", "High", "Moderate", "Low"]
    confidence_label: Literal["High", "Moderate", "Low"]
    formula: str
    methodology_note: str


class PreparednessByAudience(BaseModel):
    individuals: List[str]
    students: List[str]
    businesses: List[str]
    educational_institutions: List[str]
    urban_communities: List[str]


class RiskItem(BaseModel):
    id: str
    title: str
    short_teaser: str
    description: str
    category: str
    category_name: str
    emergence_year: int = Field(..., ge=2026, le=2031)
    emergence_window: str
    epistemic_stage: Literal[
        "existing_risk", "developing_trend", "speculative_scenario"
    ]
    likelihood_score: int = Field(..., ge=0, le=100)
    likelihood_label: str
    impact_score: int = Field(..., ge=0, le=100)
    impact_severity: Literal["Critical", "High", "Moderate", "Low"]
    confidence_score: int = Field(..., ge=0, le=100)
    confidence_level: Literal["High", "Moderate", "Low"]
    composite_score: float = Field(..., ge=0, le=100)
    verified_evidence_summary: str
    potential_future_scenario: str
    uncertainty_and_limitations: str
    evidence_and_references: List[EvidenceItem]
    affected_population: List[str]
    early_warning_indicators: List[str]
    recommended_mitigation_steps: List[str]
    preparedness_by_audience: PreparednessByAudience
    is_illustrative_demo: bool = True


class CategorySummary(BaseModel):
    slug: str
    name: str
    short_name: str
    accent: str
    summary: str
    radar_angle: int
    risk_count: int
    high_impact_count: int
    average_composite_score: float
    top_risk_id: str
    top_risk_title: str
    top_risk_teaser: str


class RiskListResponse(BaseModel):
    total: int
    is_illustrative_demo: bool = True
    disclaimer: str
    items: List[RiskItem]


class RiskDetailResponse(BaseModel):
    risk: RiskItem
    score_breakdown: ScoreBreakdown


class TimelineYearGroup(BaseModel):
    year: int
    stage_counts: Dict[str, int]
    risks: List[RiskItem]


class TimelineResponse(BaseModel):
    years: List[TimelineYearGroup]
    epistemic_legend: Dict[str, str]


class AnalyzeRequest(BaseModel):
    risk_id: str = Field(..., min_length=2, max_length=100)
    focus_context: Optional[str] = Field(default=None, max_length=400)


class AnalyzeResponse(BaseModel):
    risk_id: str
    risk_title: str
    mode: Literal["live_ai", "demo"]
    provider_label: str
    notice: str
    root_causes: List[str]
    development_pathways: List[str]
    potential_consequences: List[str]
    affected_groups: List[str]
    early_warning_indicators: List[str]
    prevention_strategies: List[str]
    uncertainty_and_evidence_gaps: str
    score_breakdown: ScoreBreakdown


class ScenarioRequest(BaseModel):
    risk_id: str = Field(..., min_length=2, max_length=100)
    target_year: int = Field(default=2031, ge=2026, le=2031)


class ScenarioBranch(BaseModel):
    name: Literal["Optimistic", "Most Plausible", "High-Impact Adverse"]
    summary: str
    key_drivers: List[str]
    assumptions: List[str]
    uncertainty_bounds: str
    projected_severity: str


class ScenarioResponse(BaseModel):
    risk_id: str
    risk_title: str
    target_year: int
    mode: Literal["live_ai", "demo"]
    provider_label: str
    notice: str
    scenarios: List[ScenarioBranch]


class ChatTurn(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(..., min_length=1, max_length=2000)


class ChatRequest(BaseModel):
    risk_id: str = Field(..., min_length=2, max_length=100)
    question: str = Field(..., min_length=2, max_length=1000)
    history: List[ChatTurn] = Field(default_factory=list, max_length=12)


class ChatResponse(BaseModel):
    risk_id: str
    risk_title: str
    mode: Literal["live_ai", "demo"]
    provider_label: str
    notice: str
    answer: str
    grounded_facts_used: List[str]
    uncertainty_statement: str
    missing_evidence: List[str]


class DashboardCategoryStat(BaseModel):
    slug: str
    name: str
    count: int
    high_or_critical_count: int
    average_score: float


class DashboardTimelineStat(BaseModel):
    year: int
    count: int
    existing_risk: int
    developing_trend: int
    speculative_scenario: int


class DashboardSummaryResponse(BaseModel):
    total_risks: int
    high_impact_risks: int
    critical_risks: int
    average_composite_score: float
    ai_mode: Literal["live_ai", "demo"]
    ai_provider_label: str
    category_distribution: List[DashboardCategoryStat]
    severity_distribution: Dict[str, int]
    timeline_distribution: List[DashboardTimelineStat]
    recently_explored_defaults: List[str]
    data_notice: str


class PreparednessGuideResponse(BaseModel):
    audience: str
    category: Optional[str] = None
    disclaimer: str
    recommendations: List[Dict[str, object]]


class ApiErrorResponse(BaseModel):
    error: str
    detail: str
    code: str
