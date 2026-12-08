"""Shared AquaPulse demonstration records and prediction formulas.

Neighborhood, forecast, and FutureSim figures are sample planning estimates.
They are not live municipal measurements.
"""

from typing import Dict, List


NEIGHBORHOODS: List[dict] = [
    {"id": "riverside", "name": "Riverside", "zone": "Zone A", "latitude": 28.6139, "longitude": 77.2090, "risk": 82, "classification": "Critical", "demand": 18.4, "supply": 14.8, "rainfall": 18, "temperature": 34, "groundwater": 42, "population": 18400, "trend": "rising", "confidence": 78},
    {"id": "northgate", "name": "Northgate", "zone": "Zone B", "latitude": 28.6346, "longitude": 77.2167, "risk": 67, "classification": "High", "demand": 15.1, "supply": 13.6, "rainfall": 24, "temperature": 32, "groundwater": 55, "population": 14200, "trend": "rising", "confidence": 81},
    {"id": "lakeside", "name": "Lakeside", "zone": "Zone C", "latitude": 28.5864, "longitude": 77.2311, "risk": 54, "classification": "Moderate", "demand": 12.8, "supply": 12.2, "rainfall": 31, "temperature": 31, "groundwater": 61, "population": 12100, "trend": "stable", "confidence": 84},
    {"id": "old-town", "name": "Old Town", "zone": "Zone D", "latitude": 28.6504, "longitude": 77.2334, "risk": 74, "classification": "High", "demand": 16.7, "supply": 13.9, "rainfall": 20, "temperature": 33, "groundwater": 48, "population": 16800, "trend": "rising", "confidence": 76},
    {"id": "greenville", "name": "Greenville", "zone": "Zone E", "latitude": 28.5764, "longitude": 77.2052, "risk": 31, "classification": "Low", "demand": 9.6, "supply": 12.1, "rainfall": 39, "temperature": 29, "groundwater": 72, "population": 9800, "trend": "falling", "confidence": 88},
]

ANOMALIES: List[dict] = [
    {"id": "AQP-1042", "location": "Riverside Main Line", "neighborhood": "Riverside", "severity": "Critical", "detected_at": "2026-12-07 08:42", "evidence": "Night-flow consumption remained 31% above the 30-day baseline.", "priority": "Inspect within 2 hours", "status": "Investigating", "suspected": True},
    {"id": "AQP-1038", "location": "Northgate Sector 4", "neighborhood": "Northgate", "severity": "High", "detected_at": "2026-12-07 07:18", "evidence": "Three consecutive low-demand-hour readings exceeded the adaptive threshold.", "priority": "Inspect within 6 hours", "status": "Assigned", "suspected": True},
    {"id": "AQP-1031", "location": "Old Town Pump J-12", "neighborhood": "Old Town", "severity": "Moderate", "detected_at": "2026-12-06 21:06", "evidence": "Sudden 18% pressure-correlated consumption increase.", "priority": "Inspect within 24 hours", "status": "Under Review", "suspected": True},
]

REPORTS: List[dict] = [
    {"id": "RPT-219", "type": "Suspected leakage", "location": "Riverside, Lotus Avenue", "description": "Water pooling near a public connection since this morning.", "status": "Assigned", "created_at": "2026-12-07 08:10", "reporter": "Community resident"},
    {"id": "RPT-216", "type": "Supply interruption", "location": "Old Town, 14th Street", "description": "No supply during scheduled service window.", "status": "Under Review", "created_at": "2026-12-07 06:48", "reporter": "Community resident"},
    {"id": "RPT-208", "type": "Infrastructure problem", "location": "Northgate Pump H", "description": "Abnormal vibration reported by on-site caretaker.", "status": "Resolved", "created_at": "2026-12-06 16:22", "reporter": "Infrastructure manager"},
]

RECOMMENDATIONS: List[dict] = [
    {"id": "REC-81", "issue": "Riverside has the highest projected stress and a 3.6 ML/day gap.", "reason": "Demand is rising while 18 mm rainfall and lower groundwater availability constrain supply.", "action": "Dispatch a leak-inspection crew and issue temporary evening-use guidance.", "priority": "Critical", "location": "Riverside", "expected_benefit": "Estimated 8–12% demand reduction if actions are completed.", "status": "Pending"},
    {"id": "REC-79", "issue": "Northgate has sustained low-demand-hour anomalies.", "reason": "Consumption exceeds its adaptive baseline across three readings.", "action": "Validate meter data and inspect the Sector 4 distribution segment.", "priority": "High", "location": "Northgate", "expected_benefit": "Potentially avoid 1.2–2.1 ML/day of suspected loss.", "status": "Pending"},
    {"id": "REC-77", "issue": "Old Town groundwater availability is below the city median.", "reason": "Increasing demand is combined with below-average rainfall.", "action": "Rebalance zonal supply and prioritize pressure management.", "priority": "High", "location": "Old Town", "expected_benefit": "Estimated 5–7% peak-hour demand reduction.", "status": "In Progress"},
]


def supply_gap(area: dict) -> float:
    return round(area["demand"] - area["supply"], 1)


def build_demand_forecast() -> dict:
    labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    actual = [68.2, 69.4, 70.1, 71.8, 72.4, 73.1, 72.6]
    forecast = [72.6, 73.3, 74.8, 75.4, 74.9, 76.1, 77.0]
    return {
        "demonstration": True,
        "daily": actual,
        "labels": labels,
        "forecast": forecast,
        "weekly_total": 522.9,
        "monthly_estimate": 2240,
        "peak_demand": {"day": "Sunday", "value": 77.0, "unit": "ML/day"},
        "assumption": "Forecast is a transparent baseline trend, not a calibrated real-world prediction.",
    }


def build_stress_forecast() -> dict:
    horizons = []
    gap_now = sum(area["demand"] - area["supply"] for area in NEIGHBORHOODS)
    for _hours, label, increment in (
        (24, "Next 24 hours", 2),
        (168, "Next 7 days", 5),
        (720, "Next 30 days", 9),
    ):
        score = min(100, 62 + increment)
        horizons.append({
            "horizon": label,
            "stress_score": score,
            "classification": "High" if score < 80 else "Critical",
            "demand": 72.6 + increment * 1.2,
            "gap": gap_now + increment,
            "confidence": 78 - increment // 3,
        })
    return {
        "demonstration": True,
        "horizons": horizons,
        "disclaimer": "Projected values use a transparent weighted baseline and are not guaranteed outcomes.",
    }


def build_environment_indicators() -> dict:
    return {
        "demonstration": True,
        "period": "30-day demonstration window",
        "rainfall": {"value": 24.6, "unit": "mm", "trend": "-18%", "baseline": 30},
        "temperature": {"value": 32.4, "unit": "C", "trend": "+1.8 C", "baseline": 30.6},
        "groundwater": {"value": 55.8, "unit": "index", "trend": "-6%", "baseline": 59.4},
        "seasonal_phase": "Dry-season demand pressure",
        "notice": "Environmental indicators are simulated demonstration inputs, not measured real-world observations.",
    }


def build_future_simulation(inputs: Dict[str, float]) -> dict:
    """Same three-scenario formula the FutureSim API persists."""
    baseline_demand = 72.6
    baseline_supply = 66.6

    def calculate(
        rainfall: float,
        population: float,
        demand: float,
        disruption: float,
        conservation: float,
        inspection: float,
    ) -> dict:
        projected_demand = baseline_demand * (1 + population / 100) * (1 + demand / 100)
        rainfall_factor = 1 + rainfall / 100
        supply = baseline_supply * rainfall_factor * (1 - disruption / 100)
        demand_after_action = projected_demand * (1 - conservation / 100)
        gap = demand_after_action - supply
        pressure = max(0, gap / demand_after_action) * 100
        stress = round(max(8, min(100,
            28 + pressure * 1.25
            + max(0, -rainfall) * 0.45
            + disruption * 0.35
            - inspection * 0.08
            - conservation * 0.45
        )))
        if stress < 40:
            classification = "Low"
        elif stress < 60:
            classification = "Moderate"
        elif stress < 80:
            classification = "High"
        else:
            classification = "Critical"
        return {
            "projected_demand": round(demand_after_action, 1),
            "available_supply": round(max(0, supply), 1),
            "gap": round(gap, 1),
            "stress_score": stress,
            "classification": classification,
            "estimated_savings": round(projected_demand - demand_after_action, 1),
        }

    rainfall = float(inputs.get("rainfall_change", 0))
    population = float(inputs.get("population_growth", 0))
    demand = float(inputs.get("demand_growth", 0))
    disruption = float(inputs.get("supply_disruption", 0))
    conservation = float(inputs.get("conservation", 0))
    inspections = float(inputs.get("inspections", 0))

    baseline = calculate(0, 2.0, 4.0, 5.0, 0, 0)
    stress = calculate(rainfall, population, demand, disruption, 0, 0)
    resilient = calculate(rainfall, population, demand, disruption, conservation, inspections)
    return {
        "demonstration": True,
        "horizon": "2031 planning simulation",
        "formula_notice": "Demand and supply are scenario calculations using normalized demonstration assumptions. Outputs are not forecasts or guarantees.",
        "inputs": {
            "rainfall_change": rainfall,
            "population_growth": population,
            "demand_growth": demand,
            "supply_disruption": disruption,
            "conservation": conservation,
            "inspections": inspections,
        },
        "scenarios": {
            "baseline": {"name": "Baseline Future", **baseline},
            "stress": {"name": "Water Stress Future", **stress},
            "resilient": {"name": "Resilient Future", **resilient},
        },
        "comparison": {
            "stress_vs_resilient_demand": round(stress["projected_demand"] - resilient["projected_demand"], 1),
            "stress_vs_resilient_gap": round(stress["gap"] - resilient["gap"], 1),
            "stress_vs_resilient_risk": round(stress["stress_score"] - resilient["stress_score"]),
        },
    }
