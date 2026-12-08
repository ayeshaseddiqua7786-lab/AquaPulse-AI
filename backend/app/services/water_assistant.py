"""AquaPulse assistant grounded in demonstration records and prediction formulas.

A configured LLM is asked to answer from that context. If no provider is
configured, or the provider call fails, a deterministic reply is returned and
labeled as a data fallback rather than a live model answer.
"""

import json
import re
from typing import Dict, List, Optional, Sequence

import httpx

from app.core.config import get_settings
from app.data.platform import (
    ANOMALIES,
    NEIGHBORHOODS,
    RECOMMENDATIONS,
    REPORTS,
    build_demand_forecast,
    build_environment_indicators,
    build_future_simulation,
    build_stress_forecast,
    supply_gap,
)
from app.database import list_future_simulations, list_reports


OUTSIDE_DATASET_CITIES = (
    "bangalore",
    "bengaluru",
    "mumbai",
    "bombay",
    "chennai",
    "hyderabad",
    "kolkata",
    "calcutta",
    "pune",
    "ahmedabad",
    "jaipur",
    "lucknow",
    "kochi",
    "surat",
    "indore",
)

GREETINGS = {
    "hi",
    "hii",
    "hiii",
    "hello",
    "helo",
    "hey",
    "heya",
    "yo",
    "sup",
    "hola",
    "namaste",
    "hlo",
    "hlw",
    "good morning",
    "good afternoon",
    "good evening",
}

FOLLOW_UP = re.compile(
    r"\b(there|that neighborhood|that area|this area|its|it's|their|same one)\b"
)


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", text.lower())).strip()


def _matching_neighborhoods(text: str) -> List[dict]:
    cleaned = _clean(text)
    found = []
    for area in NEIGHBORHOODS:
        name = area["name"].lower()
        if name in cleaned or area["id"].replace("-", " ") in cleaned:
            found.append(area)
    return found


def _resolve_neighborhoods(question: str, history: Sequence[dict]) -> List[dict]:
    direct = _matching_neighborhoods(question)
    if direct:
        return direct
    cleaned = _clean(question)
    if FOLLOW_UP.search(cleaned) or len(cleaned.split()) <= 5:
        for turn in reversed(history):
            found = _matching_neighborhoods(
                str(turn.get("content", turn.get("text", "")))
            )
            if found:
                return [found[-1]]
    return []


def _is_greeting(question: str) -> bool:
    cleaned = _clean(question)
    if cleaned in GREETINGS:
        return True
    return bool(re.fullmatch(r"h+l+o+", cleaned) or re.fullmatch(r"h+i+", cleaned) or re.fullmatch(r"he+y+", cleaned))


def _outside_cities(question: str) -> List[str]:
    cleaned = _clean(question)
    found = []
    for city in OUTSIDE_DATASET_CITIES:
        if re.search(rf"\b{re.escape(city)}\b", cleaned):
            found.append(city.title() if city != "bengaluru" else "Bengaluru")
    return found


def _intents(question: str) -> set:
    cleaned = _clean(question)
    tags = set()
    if re.search(r"\b(anomal\w*|leak\w*|inspection|inspect)\b", cleaned):
        tags.add("anomaly")
    if re.search(r"\b(rain|rainfall|monsoon)\b", cleaned):
        tags.add("rainfall")
    if re.search(r"\b(forecast|next 24|next 7|next 30|weekly demand|peak demand|water stress forecast)\b", cleaned):
        tags.add("forecast")
    if re.search(r"\b(futuresim|future sim|2031|scenario|simulation|conservation|what if)\b", cleaned):
        tags.add("futuresim")
    if re.search(r"\b(report|reports|complaint|resident)\b", cleaned):
        tags.add("reports")
    if re.search(r"\b(recommend\w*|what should|action|reduce|mitigat\w*|what can we do)\b", cleaned):
        tags.add("actions")
    if re.search(r"\b(highest|most stressed|worst|most critical|biggest gap|largest gap)\b", cleaned):
        tags.add("highest")
    if (
        re.search(r"\b(lowest|least|safest|surplus|shortage|deficit|scarce)\b", cleaned)
        or "water less" in cleaned
        or "less water" in cleaned
        or "where is water" in cleaned
    ):
        tags.add("shortage")
    if re.search(r"\b(groundwater)\b", cleaned):
        tags.add("groundwater")
    if re.search(r"\b(temperature|hotter|weather)\b", cleaned):
        tags.add("weather")
    if "stress" in cleaned and "highest" not in tags and "shortage" not in tags:
        tags.add("stress")
    return tags


def _area_sentence(area: dict) -> str:
    gap = supply_gap(area)
    balance = f"a {gap} ML/day deficit" if gap > 0 else f"a {abs(gap)} ML/day surplus"
    return (
        f"{area['name']} ({area['zone']}) has demonstration stress {area['risk']}/100 "
        f"({area['classification']}), demand {area['demand']} ML/day, supply {area['supply']} ML/day "
        f"({balance}), rainfall {area['rainfall']} mm, temperature {area['temperature']} C, "
        f"and groundwater index {area['groundwater']} (trend: {area['trend']})."
    )


def _ranked(key: str, reverse: bool = True) -> List[dict]:
    if key == "gap":
        return sorted(NEIGHBORHOODS, key=lambda area: area["demand"] - area["supply"], reverse=reverse)
    return sorted(NEIGHBORHOODS, key=lambda area: area[key], reverse=reverse)


def _reports() -> List[dict]:
    stored = list_reports()
    return stored or list(REPORTS)


def _coverage_note(cities: Sequence[str]) -> str:
    label = ", ".join(cities) if cities else "that city"
    return (
        f"AquaPulse has no demonstration neighborhoods for {label}, and no live municipal "
        f"water measurements are connected for it. I cannot say where water is scarce there."
    )


def _sample_scope() -> str:
    return (
        "The only loaded areas are five demonstration neighborhoods with sample coordinates "
        "near Delhi: Riverside, Northgate, Lakeside, Old Town, and Greenville. "
        "Every figure below is a demonstration estimate, not a live reading."
    )


def deterministic_answer(question: str, history: Sequence[dict], context: dict) -> str:
    if _is_greeting(question):
        return (
            "Hello. I can answer from AquaPulse's demonstration records: neighborhood stress, "
            "supply gaps, the demand forecast, rainfall indicators, suspected anomalies, "
            "community reports, and FutureSim scenarios. I will not invent live water measurements."
        )

    cities = _outside_cities(question)
    tags = _intents(question)
    areas = _resolve_neighborhoods(question, history)
    sections: List[str] = []

    if cities:
        sections.append(_coverage_note(cities))
        sections.append(_sample_scope())

    if areas and not cities:
        for area in areas:
            sections.append(_area_sentence(area))
            if "rainfall" in tags:
                sections.append(
                    f"In the demonstration snapshot, {area['name']} rainfall is {area['rainfall']} mm. "
                    "That is a sample input, not a live rain gauge."
                )
            if "groundwater" in tags:
                sections.append(
                    f"{area['name']}'s demonstration groundwater index is {area['groundwater']}. "
                    "No government groundwater monitor is connected."
                )
        if "anomaly" in tags:
            related = [item for item in ANOMALIES if any(item["neighborhood"] == area["name"] for area in areas)]
            if related:
                sections.append(_anomaly_lines(related))
            else:
                sections.append("No suspected anomaly is stored for that neighborhood.")
    elif "highest" in tags or ("stress" in tags and "shortage" not in tags):
        top = _ranked("risk")[0]
        sections.append(
            f"The highest predicted water stress in the demonstration set is {top['name']} "
            f"at {top['risk']}/100 ({top['classification']})."
        )
        sections.append(_area_sentence(top))
        sections.append("This ranking uses the sample stress scores. It is not a live citywide sensor ranking.")
    elif "shortage" in tags:
        tightest = _ranked("gap")[0]
        easiest = _ranked("risk", reverse=False)[0]
        gap = supply_gap(tightest)
        sections.append(
            f"Inside the demonstration set, the largest estimated supply deficit is {tightest['name']}: "
            f"demand {tightest['demand']} ML/day versus supply {tightest['supply']} ML/day "
            f"({gap} ML/day gap), stress {tightest['risk']}/100 ({tightest['classification']})."
        )
        sections.append(
            f"The lowest stress score is {easiest['name']} at {easiest['risk']}/100 "
            f"({easiest['classification']}), with demand {easiest['demand']} ML/day and supply {easiest['supply']} ML/day."
        )
        sections.append("These are sample planning estimates, not live supply measurements.")

    if "rainfall" in tags and not (areas and not cities):
        environment = context["environment"]["rainfall"]
        lines = [
            f"{area['name']} {area['rainfall']} mm" for area in _ranked("rainfall", reverse=False)
        ]
        sections.append(
            f"Demonstration rainfall by neighborhood, lowest first: {', '.join(lines)}. "
            f"The 30-day demonstration rainfall indicator is {environment['value']} {environment['unit']} "
            f"(trend {environment['trend']} versus a {environment['baseline']} mm baseline). "
            "These are simulated inputs, not live gauges."
        )

    if "groundwater" in tags and not (areas and not cities):
        lines = [f"{area['name']} {area['groundwater']}" for area in _ranked("groundwater", reverse=False)]
        indicator = context["environment"]["groundwater"]
        sections.append(
            f"Demonstration groundwater index, lowest first: {', '.join(lines)}. "
            f"The window indicator is {indicator['value']} (trend {indicator['trend']}). "
            "No official groundwater monitor is connected."
        )

    if "weather" in tags and "rainfall" not in tags:
        temperature = context["environment"]["temperature"]
        sections.append(
            f"The demonstration temperature indicator is {temperature['value']} {temperature['unit']} "
            f"(trend {temperature['trend']}). Neighborhood sample temperatures range from "
            f"{_ranked('temperature', reverse=False)[0]['temperature']} C to "
            f"{_ranked('temperature')[0]['temperature']} C. These are not live weather observations; "
            "Nearby can request Open-Meteo context separately."
        )

    if "forecast" in tags or ("stress" in tags and "highest" not in tags and not areas):
        demand = context["demand_forecast"]
        horizons = context["stress_forecast"]["horizons"]
        horizon_text = "; ".join(
            f"{item['horizon']}: stress {item['stress_score']}/100 ({item['classification']}), "
            f"demand {item['demand']} ML/day"
            for item in horizons
        )
        peak = demand["peak_demand"]
        sections.append(
            f"The demonstration demand series ends at {demand['daily'][-1]} ML/day, with a baseline forecast "
            f"rising toward {demand['forecast'][-1]} ML/day. Peak labeled day is {peak['day']} at {peak['value']} {peak['unit']}. "
            f"Stress horizons: {horizon_text}. {demand['assumption']}"
        )

    if "anomaly" in tags and not (areas and not cities):
        sections.append(_anomaly_lines(ANOMALIES))

    if "reports" in tags:
        reports = context["reports"]
        if not reports:
            sections.append("No community reports are stored yet.")
        else:
            lines = [
                f"{item['id']} ({item['status']}) {item['type']} at {item['location']}"
                for item in reports[:5]
            ]
            sections.append(
                "Community reports currently stored for this demo: " + "; ".join(lines) + "."
            )

    if "actions" in tags:
        lines = [
            f"{item['location']}: {item['action']} ({item['priority']})"
            for item in RECOMMENDATIONS
        ]
        sections.append("Demonstration recommendations: " + " ".join(lines))

    if "futuresim" in tags:
        sections.append(_futuresim_text(context))

    if not sections:
        return (
            "I don't have a grounded answer for that in AquaPulse's current records. "
            "Ask about a demonstration neighborhood, which area has the highest stress, "
            "rainfall, suspected anomalies, community reports, the demand forecast, or a FutureSim scenario. "
            "I will not invent live water measurements for cities that are not in the dataset."
        )

    # Drop duplicate sentences while keeping order.
    unique: List[str] = []
    for section in sections:
        if section not in unique:
            unique.append(section)
    return " ".join(unique)


def _anomaly_lines(items: Sequence[dict]) -> str:
    lines = [
        f"{item['id']} at {item['location']} ({item['neighborhood']}) is a suspected {item['severity'].lower()} anomaly, "
        f"status {item['status']}. Evidence on file: {item['evidence']}"
        for item in items
    ]
    return (
        "Suspected anomalies only — none of these are confirmed physical leaks. "
        + " ".join(lines)
    )


def _futuresim_text(context: dict) -> str:
    preview = context["default_futuresim"]
    stress = preview["scenarios"]["stress"]
    resilient = preview["scenarios"]["resilient"]
    baseline = preview["scenarios"]["baseline"]
    text = (
        "FutureSim is a 2031 planning calculation, not a forecast. "
        f"With the simulator's current default assumptions, Baseline Future stress is {baseline['stress_score']}/100, "
        f"Water Stress Future is {stress['stress_score']}/100 (gap {stress['gap']} ML/day), and Resilient Future is "
        f"{resilient['stress_score']}/100 (gap {resilient['gap']} ML/day) after conservation and inspections. "
        f"{preview['formula_notice']}"
    )
    saved = context["saved_simulations"]
    if saved:
        latest = saved[0]
        scenarios = latest.get("scenarios") or {}
        stress_saved = (scenarios.get("stress") or {})
        resilient_saved = (scenarios.get("resilient") or {})
        if stress_saved and resilient_saved:
            text += (
                f" The latest simulation saved in SQLite at {latest.get('created_at')} shows "
                f"stress {stress_saved.get('stress_score')}/100 versus resilient {resilient_saved.get('stress_score')}/100."
            )
    else:
        text += " No FutureSim run is saved in the database yet."
    return text


def build_assistant_context() -> dict:
    reports = _reports()
    neighborhoods = []
    for area in NEIGHBORHOODS:
        neighborhoods.append({
            **area,
            "gap_ml_per_day": supply_gap(area),
            "data_status": "demonstration_estimate",
        })
    return {
        "coverage": _sample_scope(),
        "not_connected": [
            "Live municipal supply",
            "Verified tap-water quality",
            "Official groundwater monitors",
            "Any city outside the five demonstration neighborhoods",
        ],
        "neighborhoods": neighborhoods,
        "anomalies": ANOMALIES,
        "reports": reports[:8],
        "recommendations": RECOMMENDATIONS,
        "demand_forecast": build_demand_forecast(),
        "stress_forecast": build_stress_forecast(),
        "environment": build_environment_indicators(),
        "saved_simulations": list_future_simulations(limit=1),
        "default_futuresim": build_future_simulation({
            "rainfall_change": -18,
            "population_growth": 8,
            "demand_growth": 12,
            "supply_disruption": 10,
            "conservation": 12,
            "inspections": 60,
        }),
    }


def _fallback_notice(provider_error: Optional[str]) -> str:
    if provider_error:
        return (
            "The configured AI provider was unavailable ("
            + provider_error
            + "). This reply was assembled from AquaPulse demonstration records and formulas. "
            "It is not a live model answer."
        )
    return (
        "No live model answered this question. LLM_PROVIDER is demo or LLM_API_KEY is empty. "
        "This reply was assembled from AquaPulse demonstration records and formulas. "
        "It is not a live model answer."
    )


def _gemini_model(model: str) -> str:
    if not model or model.startswith("gpt-"):
        return "gemini-2.5-flash"
    return model


async def _call_llm(question: str, history: Sequence[dict], context: dict) -> tuple:
    settings = get_settings()
    if not settings.is_live_ai_enabled:
        return None, None

    system_prompt = (
        "You are AquaPulse's water-planning assistant. Answer the user's question using ONLY the JSON context. "
        "All neighborhood, rainfall, groundwater, forecast, anomaly, and FutureSim numbers are demonstration estimates, "
        "not live utility measurements. If the user asks about a city or place that is not in the context, say it is "
        "outside the demonstration dataset and do not invent measurements, street names, or sensor readings for it. "
        "Suspected anomalies are not confirmed leaks. Use prior turns when the question refers to an earlier neighborhood. "
        "Respond with JSON only: {\"answer\": \"plain text\"}."
    )
    user_prompt = json.dumps({
        "history": list(history)[-6:],
        "question": question,
        "context": context,
    })

    provider = settings.llm_provider
    timeout = settings.llm_timeout_seconds
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            if provider == "gemini":
                model = _gemini_model(settings.llm_model)
                response = await client.post(
                    "https://generativelanguage.googleapis.com/v1beta/models/"
                    f"{model}:generateContent?key={settings.llm_api_key}",
                    headers={"Content-Type": "application/json"},
                    json={
                        "systemInstruction": {"parts": [{"text": system_prompt}]},
                        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                        "generationConfig": {
                            "temperature": 0.2,
                            "responseMimeType": "application/json",
                        },
                    },
                )
                response.raise_for_status()
                candidates = response.json().get("candidates") or []
                if not candidates:
                    return None, "Gemini returned no candidates"
                text = candidates[0]["content"]["parts"][0]["text"]
                return _parse_model_answer(text), None

            base_url = settings.llm_base_url.rstrip("/") if settings.llm_base_url else "https://api.openai.com/v1"
            response = await client.post(
                f"{base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {settings.llm_api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": settings.llm_model or "gpt-4o-mini",
                    "temperature": 0.2,
                    "response_format": {"type": "json_object"},
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                },
            )
            response.raise_for_status()
            text = response.json()["choices"][0]["message"]["content"]
            return _parse_model_answer(text), None
    except httpx.HTTPStatusError as exc:
        return None, f"HTTP {exc.response.status_code}"
    except httpx.TimeoutException:
        return None, "request timed out"
    except (httpx.HTTPError, KeyError, IndexError, TypeError, json.JSONDecodeError):
        return None, "response could not be read"


def _parse_model_answer(text: str) -> Optional[str]:
    payload = json.loads(text)
    answer = str(payload.get("answer", "")).strip()
    if len(answer) < 2:
        return None
    return answer


async def answer_water_question(question: str, history: Optional[Sequence[dict]] = None) -> dict:
    turns = list(history or [])[-8:]
    context = build_assistant_context()
    settings = get_settings()
    provider_error = None
    live_answer = None
    if settings.is_live_ai_enabled:
        live_answer, provider_error = await _call_llm(question, turns, context)

    if live_answer:
        provider = settings.llm_provider
        model = _gemini_model(settings.llm_model) if provider == "gemini" else settings.llm_model
        return {
            "answer": live_answer,
            "source": f"Live model ({provider}: {model}) grounded in AquaPulse demonstration records",
            "mode": "live_ai",
            "demonstration": True,
            "notice": "The model was instructed to use only AquaPulse demonstration records and to avoid inventing live measurements.",
            "provider": provider,
        }

    return {
        "answer": deterministic_answer(question, turns, context),
        "source": "Deterministic AquaPulse data fallback",
        "mode": "deterministic_fallback",
        "demonstration": True,
        "notice": _fallback_notice(provider_error),
        "provider": None,
    }
