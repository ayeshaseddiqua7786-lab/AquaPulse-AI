"""Transparent risk scoring engine for Future Risk Radar 2031."""

from app.schemas.risk import ScoreBreakdown


def classify_severity(impact_score: int) -> str:
    """Map numeric impact score (0-100) to severity band."""
    if impact_score >= 85:
        return "Critical"
    if impact_score >= 70:
        return "High"
    if impact_score >= 45:
        return "Moderate"
    return "Low"


def classify_confidence(confidence_score: int) -> str:
    """Map numeric confidence score (0-100) to confidence label."""
    if confidence_score >= 75:
        return "High"
    if confidence_score >= 50:
        return "Moderate"
    return "Low"


def classify_likelihood(likelihood_score: int) -> str:
    """Map numeric likelihood score (0-100) to qualitative likelihood label."""
    if likelihood_score >= 75:
        return "Very Likely (Illustrative)"
    if likelihood_score >= 55:
        return "Plausible (Illustrative)"
    if likelihood_score >= 35:
        return "Moderate / Conditional"
    return "Low / Speculative"


def compute_score_breakdown(
    likelihood_score: int,
    impact_score: int,
    confidence_score: int,
) -> ScoreBreakdown:
    """Compute a transparent composite prioritization score.

    Formula:
        base_risk = 0.45 * likelihood + 0.55 * impact
        confidence_factor = 0.70 + 0.30 * (confidence / 100)
        composite_score = round(base_risk * confidence_factor, 1)
    """
    base_risk = 0.45 * likelihood_score + 0.55 * impact_score
    confidence_factor = 0.70 + 0.30 * (confidence_score / 100.0)
    composite = round(min(100.0, max(0.0, base_risk * confidence_factor)), 1)

    return ScoreBreakdown(
        composite_score=composite,
        likelihood_score=likelihood_score,
        impact_score=impact_score,
        confidence_score=confidence_score,
        severity_band=classify_severity(impact_score),
        confidence_label=classify_confidence(confidence_score),
        formula="Composite = (0.45 × Likelihood + 0.55 × Impact) × (0.70 + 0.30 × Confidence / 100)",
        methodology_note=(
            "This score is a transparent comparative triage heuristic—NOT a scientifically "
            "validated probability or forecast. Impact is weighted slightly higher (55%) than "
            "likelihood (45%), and lower evidence confidence dampens the score by up to 30%."
        ),
    )
