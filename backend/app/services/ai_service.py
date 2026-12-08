"""AI-powered Risk Intelligence Service with live LLM provider support and transparent Demo Mode."""

import json
import re
from typing import Any, Dict, List, Optional
import httpx

from app.core.config import Settings
from app.schemas.risk import (
    AnalyzeResponse,
    ChatResponse,
    ChatTurn,
    RiskItem,
    ScenarioBranch,
    ScenarioResponse,
)
from app.services.scoring import compute_score_breakdown


class AIService:
    """Provides risk analysis, scenario generation, and evidence-aware chat."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    @property
    def mode(self) -> str:
        return "live_ai" if self.settings.is_live_ai_enabled else "demo"

    @property
    def provider_label(self) -> str:
        if self.settings.is_live_ai_enabled:
            return f"Live AI ({self.settings.llm_provider}: {self.settings.llm_model})"
        return "Demo Mode (Deterministic Sample Intelligence — No Live LLM Called)"

    def _risk_context_dict(self, risk: RiskItem) -> Dict[str, Any]:
        return {
            "id": risk.id,
            "title": risk.title,
            "category": risk.category_name,
            "description": risk.description,
            "emergence_window": risk.emergence_window,
            "epistemic_stage": risk.epistemic_stage,
            "likelihood_score": risk.likelihood_score,
            "impact_score": risk.impact_score,
            "confidence_score": risk.confidence_score,
            "verified_evidence_summary": risk.verified_evidence_summary,
            "potential_future_scenario": risk.potential_future_scenario,
            "uncertainty_and_limitations": risk.uncertainty_and_limitations,
            "affected_population": risk.affected_population,
            "early_warning_indicators": risk.early_warning_indicators,
            "recommended_mitigation_steps": risk.recommended_mitigation_steps,
            "evidence_items": [e.model_dump() for e in risk.evidence_and_references],
        }

    async def _call_llm_json(self, system_prompt: str, user_prompt: str) -> Optional[Dict[str, Any]]:
        """Invoke configured LLM provider expecting JSON output. Returns None on failure."""
        if not self.settings.is_live_ai_enabled:
            return None

        provider = self.settings.llm_provider
        timeout = self.settings.llm_timeout_seconds

        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                if provider in {"openai", "openai_compatible"}:
                    base_url = (
                        self.settings.llm_base_url.rstrip("/")
                        if self.settings.llm_base_url
                        else "https://api.openai.com/v1"
                    )
                    resp = await client.post(
                        f"{base_url}/chat/completions",
                        headers={
                            "Authorization": f"Bearer {self.settings.llm_api_key}",
                            "Content-Type": "application/json",
                        },
                        json={
                            "model": self.settings.llm_model,
                            "temperature": 0.3,
                            "response_format": {"type": "json_object"},
                            "messages": [
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_prompt},
                            ],
                        },
                    )
                    resp.raise_for_status()
                    content = resp.json()["choices"][0]["message"]["content"]
                    return json.loads(content)

                if provider == "gemini":
                    model = self.settings.llm_model or "gemini-2.5-flash"
                    url = (
                        f"https://generativelanguage.googleapis.com/v1beta/models/"
                        f"{model}:generateContent?key={self.settings.llm_api_key}"
                    )
                    resp = await client.post(
                        url,
                        headers={"Content-Type": "application/json"},
                        json={
                            "systemInstruction": {"parts": [{"text": system_prompt}]},
                            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                            "generationConfig": {
                                "temperature": 0.3,
                                "responseMimeType": "application/json",
                            },
                        },
                    )
                    resp.raise_for_status()
                    candidates = resp.json().get("candidates", [])
                    if candidates:
                        text = candidates[0]["content"]["parts"][0]["text"]
                        return json.loads(text)
        except Exception:
            return None

        return None

    async def analyze_risk(
        self, risk: RiskItem, focus_context: Optional[str] = None
    ) -> AnalyzeResponse:
        score_breakdown = compute_score_breakdown(
            risk.likelihood_score, risk.impact_score, risk.confidence_score
        )

        if self.settings.is_live_ai_enabled:
            system_prompt = (
                "You are an evidence-aware technology risk analyst for Future Risk Radar 2031. "
                "Respond ONLY with valid JSON. Separate verified present-day evidence from speculative "
                "scenarios. Never invent citations or statistics. Explicitly identify uncertainty and evidence gaps. "
                "Required JSON keys: root_causes (list[str]), development_pathways (list[str]), "
                "potential_consequences (list[str]), affected_groups (list[str]), "
                "early_warning_indicators (list[str]), prevention_strategies (list[str]), "
                "uncertainty_and_evidence_gaps (str)."
            )
            user_prompt = json.dumps(
                {
                    "risk": self._risk_context_dict(risk),
                    "focus_context": focus_context or "General cross-sector preparedness analysis",
                }
            )
            llm_data = await self._call_llm_json(system_prompt, user_prompt)
            if llm_data and all(
                k in llm_data
                for k in [
                    "root_causes",
                    "development_pathways",
                    "potential_consequences",
                    "affected_groups",
                    "early_warning_indicators",
                    "prevention_strategies",
                    "uncertainty_and_evidence_gaps",
                ]
            ):
                return AnalyzeResponse(
                    risk_id=risk.id,
                    risk_title=risk.title,
                    mode="live_ai",
                    provider_label=self.provider_label,
                    notice=(
                        "Generated via configured live LLM provider grounded in dataset context. "
                        "Forecast elements remain exploratory and are not empirical predictions."
                    ),
                    root_causes=[str(x) for x in llm_data["root_causes"]],
                    development_pathways=[str(x) for x in llm_data["development_pathways"]],
                    potential_consequences=[str(x) for x in llm_data["potential_consequences"]],
                    affected_groups=[str(x) for x in llm_data["affected_groups"]],
                    early_warning_indicators=[str(x) for x in llm_data["early_warning_indicators"]],
                    prevention_strategies=[str(x) for x in llm_data["prevention_strategies"]],
                    uncertainty_and_evidence_gaps=str(llm_data["uncertainty_and_evidence_gaps"]),
                    score_breakdown=score_breakdown,
                )

        # Transparent Demo Mode fallback (or default when no API key is configured)
        focus_note = (
            f" Tailored focus context noted: '{focus_context.strip()}'."
            if focus_context and focus_context.strip()
            else ""
        )
        return AnalyzeResponse(
            risk_id=risk.id,
            risk_title=risk.title,
            mode="demo",
            provider_label=self.provider_label,
            notice=(
                "Demo Mode active (no external AI API key configured or upstream unavailable). "
                "Showing structured sample analysis synthesized directly from curated risk records."
                f"{focus_note}"
            ),
            root_causes=[
                f"Rapid capability and adoption scaling in {risk.category_name} outpacing verification and governance controls.",
                "Economic incentives favoring speed and cost reduction over safety auditing and resilience margins.",
                "Interconnected digital and physical dependencies amplifying localized failures.",
            ],
            development_pathways=[
                f"Near-term ({risk.emergence_window}): {risk.verified_evidence_summary}",
                f"Mid-to-late horizon (through 2031): {risk.potential_future_scenario}",
                "Trajectory diverges sharply based on regulatory enforcement, technical safeguards, and public literacy.",
            ],
            potential_consequences=[
                f"Severity potential rated {risk.impact_severity} ({risk.impact_score}/100) if safeguards lag adoption.",
                f"Primary exposure concentrated among: {', '.join(risk.affected_population[:3])}.",
                "Secondary erosion of institutional trust when failures are opaque or difficult to contest.",
            ],
            affected_groups=risk.affected_population,
            early_warning_indicators=risk.early_warning_indicators,
            prevention_strategies=risk.recommended_mitigation_steps,
            uncertainty_and_evidence_gaps=(
                f"{risk.uncertainty_and_limitations} Missing empirical data includes standardized longitudinal "
                "incident baselines through 2031 and cross-regional adoption rates."
            ),
            score_breakdown=score_breakdown,
        )

    async def generate_scenarios(
        self, risk: RiskItem, target_year: int = 2031
    ) -> ScenarioResponse:
        if self.settings.is_live_ai_enabled:
            system_prompt = (
                "You are a strategic foresight analyst for Future Risk Radar 2031. "
                "Respond ONLY with valid JSON containing key 'scenarios', a list of exactly 3 objects "
                "with keys: name ('Optimistic' | 'Most Plausible' | 'High-Impact Adverse'), "
                "summary (str), key_drivers (list[str]), assumptions (list[str]), "
                "uncertainty_bounds (str), projected_severity (str). "
                "Never present scenarios as confirmed facts or invent citations."
            )
            user_prompt = json.dumps(
                {
                    "risk": self._risk_context_dict(risk),
                    "target_year": target_year,
                }
            )
            llm_data = await self._call_llm_json(system_prompt, user_prompt)
            if llm_data and isinstance(llm_data.get("scenarios"), list) and len(llm_data["scenarios"]) == 3:
                try:
                    branches = [ScenarioBranch(**s) for s in llm_data["scenarios"]]
                    return ScenarioResponse(
                        risk_id=risk.id,
                        risk_title=risk.title,
                        target_year=target_year,
                        mode="live_ai",
                        provider_label=self.provider_label,
                        notice=(
                            f"Live AI foresight exploration for {target_year}. Scenarios illustrate conditional "
                            "assumptions rather than predictions."
                        ),
                        scenarios=branches,
                    )
                except Exception:
                    pass

        # Deterministic Demo Mode scenario branches
        horizon_note = (
            "early stabilization window"
            if target_year <= 2027
            else "mid-horizon inflection"
            if target_year <= 2029
            else "2030–2031 compounding horizon"
        )

        branches = [
            ScenarioBranch(
                name="Optimistic",
                summary=(
                    f"By {target_year} ({horizon_note}), proactive safeguards, open standards, and targeted "
                    f"mitigation significantly contain {risk.title.lower()}."
                ),
                key_drivers=[
                    risk.recommended_mitigation_steps[0],
                    "Cross-sector adoption of verifiable safety and audit standards",
                    "Early public literacy and resilient fallback procedures",
                ],
                assumptions=[
                    "Governments and industry align on enforceable baseline guardrails before 2028.",
                    "Defensive and verification technologies keep pace with misuse or operational complexity.",
                    "Funding reaches underserved institutions, not only top-tier organizations.",
                ],
                uncertainty_bounds=(
                    "Assumes high policy follow-through; slow regulatory enforcement would shift outcomes toward the plausible baseline."
                ),
                projected_severity="Moderate (Contained)",
            ),
            ScenarioBranch(
                name="Most Plausible",
                summary=(
                    f"By {target_year}, {risk.title.lower()} unfolds unevenly: leaders in high-resource sectors "
                    f"deploy controls while under-resourced groups remain exposed to {risk.short_teaser.lower()}"
                ),
                key_drivers=[
                    f"Continuation of present-day baseline: {risk.verified_evidence_summary}",
                    "Patchwork adoption of voluntary safety standards across regions",
                    "Incremental improvements in detection and human oversight",
                ],
                assumptions=[
                    f"Emergence timing stays aligned with the {risk.emergence_window} illustrative window.",
                    "No single catastrophic shock triggers an immediate global moratorium or overhaul.",
                    "Mitigation occurs reactively after visible localized incidents.",
                ],
                uncertainty_bounds=(
                    f"Confidence in baseline indicators is {risk.confidence_level} ({risk.confidence_score}/100); "
                    f"{risk.uncertainty_and_limitations}"
                ),
                projected_severity=f"{risk.impact_severity} (Uneven Exposure)",
            ),
            ScenarioBranch(
                name="High-Impact Adverse",
                summary=(
                    f"By {target_year}, rapid unguarded deployment collides with weak oversight: "
                    f"{risk.potential_future_scenario}"
                ),
                key_drivers=[
                    f"Trigger escalation: {risk.early_warning_indicators[0]}",
                    "Cost-cutting pressures removing human-in-the-loop checkpoints",
                    "Cascading spillover into adjacent infrastructure or vulnerable populations",
                ],
                assumptions=[
                    "Capability scaling outpaces defensive tooling and regulatory capacity through 2030.",
                    "Organizations prioritize short-term efficiency over resilience testing.",
                    "Incident reporting remains fragmented, delaying coordinated responses.",
                ],
                uncertainty_bounds=(
                    "Low-to-moderate probability tail scenario included for stress-testing preparedness plans; "
                    "not a forecast of inevitable failure."
                ),
                projected_severity="Critical (Stress-Test Case)",
            ),
        ]

        return ScenarioResponse(
            risk_id=risk.id,
            risk_title=risk.title,
            target_year=target_year,
            mode="demo",
            provider_label=self.provider_label,
            notice=(
                "Demo Mode active: Displaying structured illustrative scenarios with explicit assumptions. "
                "No external AI model was called."
            ),
            scenarios=branches,
        )

    async def chat_about_risk(
        self,
        risk: RiskItem,
        question: str,
        history: List[ChatTurn],
    ) -> ChatResponse:
        if self.settings.is_live_ai_enabled:
            system_prompt = (
                "You are an evidence-aware risk intelligence assistant for Future Risk Radar 2031. "
                "Answer the user's question strictly using the provided risk record. "
                "Do NOT invent statistics, citations, or confirmed predictions. "
                "If the user asks for data not in the record (e.g., exact city-level numbers, future stock impact, "
                "or unpublished benchmarks), state clearly what evidence is missing. "
                "Respond ONLY with valid JSON with keys: answer (str), grounded_facts_used (list[str]), "
                "uncertainty_statement (str), missing_evidence (list[str])."
            )
            user_prompt = json.dumps(
                {
                    "risk": self._risk_context_dict(risk),
                    "history": [h.model_dump() for h in history[-6:]],
                    "question": question,
                }
            )
            llm_data = await self._call_llm_json(system_prompt, user_prompt)
            if llm_data and "answer" in llm_data:
                return ChatResponse(
                    risk_id=risk.id,
                    risk_title=risk.title,
                    mode="live_ai",
                    provider_label=self.provider_label,
                    notice="Live AI response grounded in curated risk record.",
                    answer=str(llm_data["answer"]),
                    grounded_facts_used=[
                        str(x) for x in llm_data.get("grounded_facts_used", [])
                    ],
                    uncertainty_statement=str(
                        llm_data.get(
                            "uncertainty_statement", risk.uncertainty_and_limitations
                        )
                    ),
                    missing_evidence=[
                        str(x) for x in llm_data.get("missing_evidence", [])
                    ],
                )

        # Query-aware deterministic Demo Mode assistant
        q_lower = question.lower()
        grounded_facts: List[str] = [
            f"Verified baseline: {risk.verified_evidence_summary}",
            f"Illustrative emergence window: {risk.emergence_window} ({risk.epistemic_stage.replace('_', ' ')})",
            f"Illustrative ratings: Likelihood {risk.likelihood_score}/100, Impact {risk.impact_score}/100 ({risk.impact_severity}), Confidence {risk.confidence_score}/100 ({risk.confidence_level}).",
        ]
        missing_evidence: List[str] = [
            "Granular organization-specific or local municipal incident telemetry is not stored in this demo dataset.",
            "Post-2026 empirical outcomes cannot be verified in advance and depend on policy and technical adoption.",
        ]

        if any(w in q_lower for w in ["mitigat", "prevent", "prepare", "do", "action", "protect", "fix"]):
            steps = "\n".join(f"- {s}" for s in risk.recommended_mitigation_steps)
            answer = (
                f"Based on the curated record for **{risk.title}**, practical preparation focuses on reducing exposure "
                f"before the {risk.emergence_window} horizon:\n{steps}\n\n"
                f"For tailored steps by role (Individuals, Students, Businesses, Educational Institutions, Urban Communities), "
                f"you can also open the Preparedness Guide for {risk.category_name}."
            )
            grounded_facts.append("Mitigation steps drawn directly from risk record.")
        elif any(w in q_lower for w in ["evidence", "proof", "real", "fact", "source", "verify", "citation"]):
            ev_lines = "\n".join(
                f"- **{e.label}** ({'Verified Present-Day' if e.verified_present_day else 'Illustrative Demo Scenario'}): {e.summary}"
                for e in risk.evidence_and_references
            )
            answer = (
                f"Here is the distinction between verified present-day evidence and speculative scenarios for **{risk.title}**:\n\n"
                f"**Verified Present-Day Basis:** {risk.verified_evidence_summary}\n\n"
                f"**Evidence & Scenario Items:**\n{ev_lines}\n\n"
                f"**Potential Future Scenario (Not a Confirmed Fact):** {risk.potential_future_scenario}"
            )
            missing_evidence.append(
                "Formal academic DOI bibliographies and proprietary incident logs are intentionally omitted in this illustrative dataset rather than fabricated."
            )
        elif any(w in q_lower for w in ["who", "affect", "impact", "population", "victim", "vulnerable"]):
            pops = ", ".join(risk.affected_population)
            answer = (
                f"**{risk.title}** has an illustrative impact rating of **{risk.impact_score}/100 ({risk.impact_severity})**. "
                f"Groups most exposed in the curated assessment include: {pops}.\n\n"
                f"Early warning indicators to watch:\n"
                + "\n".join(f"- {i}" for i in risk.early_warning_indicators)
            )
        elif any(w in q_lower for w in ["score", "likelihood", "confidence", "uncertain", "accurate", "probab"]):
            breakdown = compute_score_breakdown(
                risk.likelihood_score, risk.impact_score, risk.confidence_score
            )
            answer = (
                f"The composite score for **{risk.title}** is **{breakdown.composite_score}/100** "
                f"(Likelihood: {risk.likelihood_score}, Impact: {risk.impact_score}, Confidence: {risk.confidence_score}).\n\n"
                f"**Formula:** {breakdown.formula}\n\n"
                f"**Important Limitation:** {breakdown.methodology_note}"
            )
        elif any(w in q_lower for w in ["2030", "2031", "when", "timeline", "year", "future", "scenario"]):
            answer = (
                f"In this illustrative radar, **{risk.title}** is mapped to **{risk.emergence_window}** "
                f"(primary horizon node: **{risk.emergence_year}**, stage: **{risk.epistemic_stage.replace('_', ' ')}**).\n\n"
                f"**Present-Day Signal:** {risk.verified_evidence_summary}\n"
                f"**Illustrative Future Pathway:** {risk.potential_future_scenario}"
            )
        else:
            # Check if the question asks about out-of-scope specifics (numbers, percentages, stock, local city)
            if re.search(r"\b(exact|percentage|how many|dollar|cost|stock|gdp|election|forecast)\b", q_lower):
                missing_evidence.insert(
                    0,
                    "Exact quantitative economic cost, headcount, or localized statistical figures for your query are not present in the curated risk record.",
                )
            answer = (
                f"Regarding **{risk.title}** ({risk.category_name}, {risk.emergence_window}):\n\n"
                f"• **Core Dynamic:** {risk.description}\n"
                f"• **Verified Present-Day Context:** {risk.verified_evidence_summary}\n"
                f"• **Illustrative Future Scenario:** {risk.potential_future_scenario}\n\n"
                f"Note: Any specifics outside the curated record—such as exact local financial losses or guaranteed 2031 outcomes—cannot be verified from available data."
            )

        return ChatResponse(
            risk_id=risk.id,
            risk_title=risk.title,
            mode="demo",
            provider_label=self.provider_label,
            notice=(
                "Demo Mode active: Context-grounded response generated deterministically from curated risk data. "
                "No external AI API was called."
            ),
            answer=answer,
            grounded_facts_used=grounded_facts,
            uncertainty_statement=risk.uncertainty_and_limitations,
            missing_evidence=missing_evidence,
        )
