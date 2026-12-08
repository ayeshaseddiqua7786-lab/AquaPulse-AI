import type { ConfidenceLevel, ScoreBreakdown, SeverityLevel } from "@/types/risk";

export function classifySeverity(impactScore: number): SeverityLevel {
  if (impactScore >= 85) return "Critical";
  if (impactScore >= 70) return "High";
  if (impactScore >= 45) return "Moderate";
  return "Low";
}

export function classifyConfidence(confidenceScore: number): ConfidenceLevel {
  if (confidenceScore >= 75) return "High";
  if (confidenceScore >= 50) return "Moderate";
  return "Low";
}

export function computeClientScore(
  likelihood: number,
  impact: number,
  confidence: number
): ScoreBreakdown {
  const baseRisk = 0.45 * likelihood + 0.55 * impact;
  const confidenceFactor = 0.7 + 0.3 * (confidence / 100);
  const composite = Math.round(Math.min(100, Math.max(0, baseRisk * confidenceFactor)) * 10) / 10;

  return {
    composite_score: composite,
    likelihood_score: likelihood,
    impact_score: impact,
    confidence_score: confidence,
    severity_band: classifySeverity(impact),
    confidence_label: classifyConfidence(confidence),
    formula:
      "Composite = (0.45 × Likelihood + 0.55 × Impact) × (0.70 + 0.30 × Confidence / 100)",
    methodology_note:
      "Transparent comparative triage heuristic—not a scientifically validated probability or prediction.",
  };
}
