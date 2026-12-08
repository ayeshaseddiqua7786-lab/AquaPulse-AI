"""AquaPulse AI demonstration API."""

from datetime import datetime, timedelta, timezone
from uuid import uuid4
from typing import Dict, List, Literal, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
import httpx
from app.core.config import get_settings
from app.database import insert_future_simulation, insert_report, list_reports, update_report_status
from app.services.water_assistant import answer_water_question

router = APIRouter()


NEIGHBORHOODS = [
    {"id":"riverside","name":"Riverside","zone":"Zone A","latitude":28.6139,"longitude":77.2090,"risk":82,"classification":"Critical","demand":18.4,"supply":14.8,"rainfall":18,"temperature":34,"groundwater":42,"population":18400,"trend":"rising","confidence":78},
    {"id":"northgate","name":"Northgate","zone":"Zone B","latitude":28.6346,"longitude":77.2167,"risk":67,"classification":"High","demand":15.1,"supply":13.6,"rainfall":24,"temperature":32,"groundwater":55,"population":14200,"trend":"rising","confidence":81},
    {"id":"lakeside","name":"Lakeside","zone":"Zone C","latitude":28.5864,"longitude":77.2311,"risk":54,"classification":"Moderate","demand":12.8,"supply":12.2,"rainfall":31,"temperature":31,"groundwater":61,"population":12100,"trend":"stable","confidence":84},
    {"id":"old-town","name":"Old Town","zone":"Zone D","latitude":28.6504,"longitude":77.2334,"risk":74,"classification":"High","demand":16.7,"supply":13.9,"rainfall":20,"temperature":33,"groundwater":48,"population":16800,"trend":"rising","confidence":76},
    {"id":"greenville","name":"Greenville","zone":"Zone E","latitude":28.5764,"longitude":77.2052,"risk":31,"classification":"Low","demand":9.6,"supply":12.1,"rainfall":39,"temperature":29,"groundwater":72,"population":9800,"trend":"falling","confidence":88},
]

ANOMALIES = [
    {"id":"AQP-1042","location":"Riverside Main Line","neighborhood":"Riverside","severity":"Critical","detected_at":"2026-12-07 08:42","evidence":"Night-flow consumption remained 31% above the 30-day baseline.","priority":"Inspect within 2 hours","status":"Investigating","suspected":True},
    {"id":"AQP-1038","location":"Northgate Sector 4","neighborhood":"Northgate","severity":"High","detected_at":"2026-12-07 07:18","evidence":"Three consecutive low-demand-hour readings exceeded the adaptive threshold.","priority":"Inspect within 6 hours","status":"Assigned","suspected":True},
    {"id":"AQP-1031","location":"Old Town Pump J-12","neighborhood":"Old Town","severity":"Moderate","detected_at":"2026-12-06 21:06","evidence":"Sudden 18% pressure-correlated consumption increase.","priority":"Inspect within 24 hours","status":"Under Review","suspected":True},
]

REPORTS = [
    {"id":"RPT-219","type":"Suspected leakage","location":"Riverside, Lotus Avenue","description":"Water pooling near a public connection since this morning.","status":"Assigned","created_at":"2026-12-07 08:10","reporter":"Community resident"},
    {"id":"RPT-216","type":"Supply interruption","location":"Old Town, 14th Street","description":"No supply during scheduled service window.","status":"Under Review","created_at":"2026-12-07 06:48","reporter":"Community resident"},
    {"id":"RPT-208","type":"Infrastructure problem","location":"Northgate Pump H","description":"Abnormal vibration reported by on-site caretaker.","status":"Resolved","created_at":"2026-12-06 16:22","reporter":"Infrastructure manager"},
]

RECOMMENDATIONS = [
    {"id":"REC-81","issue":"Riverside has the highest projected stress and a 3.6 ML/day gap.","reason":"Demand is rising while 18 mm rainfall and lower groundwater availability constrain supply.","action":"Dispatch a leak-inspection crew and issue temporary evening-use guidance.","priority":"Critical","location":"Riverside","expected_benefit":"Estimated 8–12% demand reduction if actions are completed.","status":"Pending"},
    {"id":"REC-79","issue":"Northgate has sustained low-demand-hour anomalies.","reason":"Consumption exceeds its adaptive baseline across three readings.","action":"Validate meter data and inspect the Sector 4 distribution segment.","priority":"High","location":"Northgate","expected_benefit":"Potentially avoid 1.2–2.1 ML/day of suspected loss.","status":"Pending"},
    {"id":"REC-77","issue":"Old Town groundwater availability is below the city median.","reason":"Increasing demand is combined with below-average rainfall.","action":"Rebalance zonal supply and prioritize pressure management.","priority":"High","location":"Old Town","expected_benefit":"Estimated 5–7% peak-hour demand reduction.","status":"In Progress"},
]


class ReportCreate(BaseModel):
    type: str = Field(min_length=3, max_length=80)
    location: str = Field(min_length=3, max_length=160)
    description: str = Field(min_length=10, max_length=2000)
    attachment_name: Optional[str] = None


class StatusUpdate(BaseModel):
    status: str = Field(min_length=3, max_length=40)


class LoginRequest(BaseModel):
    email: str
    password: str


class AssistantTurn(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=2000)


class AssistantRequest(BaseModel):
    question: str = Field(min_length=2, max_length=500)
    history: List[AssistantTurn] = Field(default_factory=list, max_length=12)


class FutureSimRequest(BaseModel):
    rainfall_change: float = Field(ge=-50, le=50)
    population_growth: float = Field(ge=0, le=30)
    demand_growth: float = Field(ge=-20, le=50)
    supply_disruption: float = Field(ge=0, le=60)
    conservation: float = Field(ge=0, le=40)
    inspections: float = Field(ge=0, le=100)


class NearbyQuery(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    radius_km: float = Field(default=5, ge=2, le=10)


@router.get("/health")
async def health():
    settings = get_settings()
    return {
        "status": "ok",
        "service": "AquaPulse AI API",
        "environment": "demonstration",
        "demonstration_mode": True,
        "ai_mode": (
            "live_ai" if settings.is_live_ai_enabled else "deterministic_fallback"
        ),
    }


@router.get("/api/dashboard/overview")
async def overview():
    avg_risk = round(sum(n["risk"] for n in NEIGHBORHOODS) / len(NEIGHBORHOODS))
    gap = round(sum(n["demand"] - n["supply"] for n in NEIGHBORHOODS), 1)
    return {
        "resilience_score": round(100 - avg_risk * 0.78),
        "water_stress": {"score":avg_risk,"classification":"High","confidence":80},
        "predicted_demand": {"value":72.6,"unit":"ML/day","trend":"+6.8%"},
        "supply_demand_gap": {"value":gap,"unit":"ML/day","direction":"deficit"},
        "active_anomalies":len(ANOMALIES),
        "reports_pending":sum(1 for r in REPORTS if r["status"] != "Resolved"),
        "estimated_water_saved":184.2,
        "conservation_participation":68,
        "demonstration_notice":"All values in this response are realistic demonstration estimates, not live utility measurements.",
    }


@router.get("/api/neighborhoods")
async def neighborhoods(search: Optional[str]=None):
    data = list(NEIGHBORHOODS)
    if search:
        q=search.lower()
        data=[n for n in data if q in n["name"].lower() or q in n["zone"].lower()]
    return {"total":len(data),"demonstration":True,"items":data}


def haversine_km(latitude: float, longitude: float, target_latitude: float, target_longitude: float) -> float:
    from math import atan2, cos, radians, sin, sqrt
    lat1, lon1, lat2, lon2 = map(radians, [latitude, longitude, target_latitude, target_longitude])
    lat_delta = lat2 - lat1
    lon_delta = lon2 - lon1
    a = sin(lat_delta / 2) ** 2 + cos(lat1) * cos(lat2) * sin(lon_delta / 2) ** 2
    return 6371 * 2 * atan2(sqrt(a), sqrt(max(0, 1 - a)))


@router.get("/api/nearby")
async def nearby_water_intelligence(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    radius_km: float = Query(5, ge=2, le=10),
):
    """Return demonstration nearby areas using an explicit coordinate and radius."""
    nearby_items = []
    for area in NEIGHBORHOODS:
        distance = haversine_km(latitude, longitude, area["latitude"], area["longitude"])
        if distance > radius_km:
            continue

        gap = round(area["demand"] - area["supply"], 1)
        risk_factors = [
            {
                "factor": "Demand growth",
                "detail": f"Population estimate: {area['population']:,}; trend is {area['trend']}.",
                "severity": "High" if area["trend"] == "rising" else "Low",
            },
            {
                "factor": "Environmental pressure",
                "detail": f"{area['rainfall']} mm rainfall and {area['temperature']} C temperature in the demonstration window.",
                "severity": "High" if area["rainfall"] < 22 else "Moderate",
            },
            {
                "factor": "Supply-demand balance",
                "detail": f"Estimated {gap} ML/day gap using demonstration supply and demand values.",
                "severity": "High" if gap >= 3 else "Moderate",
            },
        ]
        forecast = [
            {"horizon": "24 hours", "stress": min(100, area["risk"] + 2), "confidence": max(55, area["confidence"] - 5)},
            {"horizon": "7 days", "stress": min(100, area["risk"] + 5), "confidence": max(50, area["confidence"] - 8)},
            {"horizon": "30 days", "stress": min(100, area["risk"] + 9), "confidence": max(45, area["confidence"] - 12)},
        ]
        alerts = []
        if gap >= 3:
            alerts.append({
                "type": "Potential supply-demand imbalance",
                "classification": "Prediction",
                "severity": area["classification"],
                "message": "Demonstration demand exceeds demonstration supply; verify with local field records.",
            })
        if area["trend"] == "rising":
            alerts.append({
                "type": "Increasing demand trend",
                "classification": "Prediction",
                "severity": "High",
                "message": "The sample trend indicates rising neighborhood demand.",
            })

        nearby_items.append({
            **area,
            "distance_km": round(distance, 2),
            "estimated_gap_ml": gap,
            "data_status": "demonstration_estimate",
            "source": "AquaPulse demonstration dataset",
            "source_type": "Simulated neighborhood intelligence",
            "freshness": "Sample snapshot: 2026-12-07",
            "risk_factors": risk_factors,
            "forecast": forecast,
            "alerts": alerts,
            "recommendations": [
                "Review distribution and pressure-management priorities.",
                "Validate meter and supply records before field intervention.",
                "Publish location-specific conservation guidance.",
            ],
        })

    nearby_items.sort(key=lambda item: item["distance_km"])
    return {
        "demonstration": True,
        "query": {"latitude": latitude, "longitude": longitude, "radius_km": radius_km},
        "total": len(nearby_items),
        "items": nearby_items,
        "data_notice": "GPS location is used only to query this demonstration area dataset. AquaPulse does not present these values as real-time verified water measurements.",
    }


@router.get("/api/data-provenance")
async def data_provenance():
    return {
        "demonstration": True,
        "registry": [
            {
                "metric": "Neighborhood demand and supply",
                "source": "AquaPulse static demonstration dataset",
                "classification": "Simulated",
                "freshness": "Static challenge sample",
                "confidence": "Not applicable",
                "usage": "Planning demonstration only",
            },
            {
                "metric": "Coordinate weather and air quality",
                "source": "Open-Meteo public APIs",
                "classification": "Forecast/model estimate",
                "freshness": "On-request provider timestamp",
                "confidence": "Provider-dependent",
                "usage": "Environmental context only",
            },
            {
                "metric": "Local water supply and groundwater",
                "source": "No verified source connected",
                "classification": "Unavailable",
                "freshness": "Unavailable",
                "confidence": "Insufficient verified local data",
                "usage": "Do not infer from GPS",
            },
        ],
    }


@router.get("/api/nearby/sources")
async def nearby_data_sources():
    return {
        "sources": [
            {
                "name": "AquaPulse demonstration dataset",
                "status": "Available",
                "verification": "Simulated",
                "coverage": "Neighborhood-level planning example",
                "fields": ["demand", "supply", "rainfall", "temperature", "groundwater", "population"],
                "freshness": "Sample snapshot",
            },
            {
                "name": "Municipal water supply records",
                "status": "Unavailable",
                "verification": "Official source required",
                "coverage": "Not connected",
                "fields": ["measured supply", "service interruptions"],
                "freshness": "Not available",
            },
            {
                "name": "Government groundwater monitoring",
                "status": "Unavailable",
                "verification": "Official source required",
                "coverage": "Not connected",
                "fields": ["groundwater level", "aquifer status"],
                "freshness": "Not available",
            },
            {
                "name": "Rainfall and weather provider",
                "status": "Available",
                "verification": "Open-Meteo weather model",
                "coverage": "Coordinate-level forecast",
                "fields": ["rainfall", "temperature"],
                "freshness": "Recent weather update",
            },
            {
                "name": "Open-Meteo air-quality provider",
                "status": "Available",
                "verification": "Environmental model",
                "coverage": "Coordinate-level AQI and pollutants",
                "fields": ["US AQI", "PM2.5", "PM10", "ozone"],
                "freshness": "Recent hourly/model update",
            },
        ],
        "notice": "Live measurements are not claimed. Source integrations can be added behind this API.",
    }


@router.get("/api/location/environment")
async def location_environment(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
):
    """Fetch location context and environmental observations from public data APIs."""
    if abs(latitude) > 90 or abs(longitude) > 180:
        raise HTTPException(status_code=422, detail="Coordinates are outside the valid range.")

    reverse_name = None
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            geocode_response = await client.get(
                "https://nominatim.openstreetmap.org/reverse",
                params={"lat": latitude, "lon": longitude, "format": "json", "zoom": 10},
                headers={"User-Agent": "AquaPulse-AI/1.0"},
            )
            if geocode_response.status_code == 200:
                geocode = geocode_response.json()
                address = geocode.get("address", {})
                reverse_name = (
                    address.get("city")
                    or address.get("town")
                    or address.get("village")
                    or address.get("county")
                    or address.get("state")
                    or geocode.get("display_name")
                )
    except Exception:
        reverse_name = None

    air_quality = None
    weather = None
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            air_response = await client.get(
                "https://air-quality-api.open-meteo.com/v1/air-quality",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "us_aqi,european_aqi,pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone",
                    "timezone": "auto",
                },
            )
            if air_response.status_code == 200:
                air_payload = air_response.json()
                current = air_payload.get("current", {})
                us_aqi = current.get("us_aqi")
                if us_aqi is not None:
                    if us_aqi <= 50:
                        category = "Good"
                        advice = "Air quality is satisfactory for most people."
                        color = "low"
                    elif us_aqi <= 100:
                        category = "Moderate"
                        advice = "Sensitive people may prefer to reduce prolonged outdoor exertion."
                        color = "moderate"
                    elif us_aqi <= 150:
                        category = "Unhealthy for sensitive groups"
                        advice = "Children, older adults, and sensitive groups should reduce prolonged outdoor exertion."
                        color = "high"
                    elif us_aqi <= 200:
                        category = "Unhealthy"
                        advice = "Reduce prolonged outdoor exertion and follow local health guidance."
                        color = "high"
                    elif us_aqi <= 300:
                        category = "Very unhealthy"
                        advice = "Avoid prolonged outdoor exertion and follow local health authorities."
                        color = "critical"
                    else:
                        category = "Hazardous"
                        advice = "Avoid outdoor exposure and follow emergency health guidance."
                        color = "critical"
                    air_quality = {
                        "status": "available",
                        "source": "Open-Meteo Air Quality API",
                        "source_type": "Third-party environmental model",
                        "freshness": current.get("time") or "Recent hourly/model update",
                        "timezone": air_payload.get("timezone"),
                        "us_aqi": us_aqi,
                        "category": category,
                        "advice": advice,
                        "color": color,
                        "pm2_5": current.get("pm2_5"),
                        "pm10": current.get("pm10"),
                        "ozone": current.get("ozone"),
                        "nitrogen_dioxide": current.get("nitrogen_dioxide"),
                        "sulphur_dioxide": current.get("sulphur_dioxide"),
                        "carbon_monoxide": current.get("carbon_monoxide"),
                    }

            weather_response = await client.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,relative_humidity_2m,precipitation,rain,weather_code",
                    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,rain_sum",
                    "hourly": "soil_moisture_0_to_7cm",
                    "forecast_days": 7,
                    "timezone": "auto",
                },
            )
            if weather_response.status_code == 200:
                weather_payload = weather_response.json()
                current = weather_payload.get("current", {})
                daily = weather_payload.get("daily", {})
                hourly = weather_payload.get("hourly", {})
                soil_values = hourly.get("soil_moisture_0_to_7cm") or []
                soil_values = [value for value in soil_values if value is not None]
                weather = {
                    "status": "available",
                    "source": "Open-Meteo Weather API",
                    "source_type": "Third-party weather forecast/model",
                    "freshness": current.get("time") or "Recent weather update",
                    "timezone": weather_payload.get("timezone"),
                    "temperature_c": current.get("temperature_2m"),
                    "humidity_percent": current.get("relative_humidity_2m"),
                    "precipitation_mm": current.get("precipitation"),
                    "rain_mm": current.get("rain"),
                    "soil_moisture": round(sum(soil_values[-24:]) / len(soil_values[-24:]), 3) if soil_values else None,
                    "seven_day_rain_mm": round(sum(value for value in (daily.get("rain_sum") or []) if value is not None), 1),
                    "dates": daily.get("time") or [],
                    "daily_rain_mm": daily.get("rain_sum") or [],
                }
    except Exception:
        pass

    if air_quality is None:
        air_quality = {
            "status": "unavailable",
            "source": "Open-Meteo Air Quality API",
            "source_type": "Third-party environmental model",
            "freshness": "Unavailable",
            "advice": "Air quality data could not be retrieved. Do not infer safety or AQI from location alone.",
        }
    if weather is None:
        weather = {
            "status": "unavailable",
            "source": "Open-Meteo Weather API",
            "source_type": "Third-party weather forecast/model",
            "freshness": "Unavailable",
            "advice": "Weather and rainfall data could not be retrieved.",
        }

    return {
        "latitude": latitude,
        "longitude": longitude,
        "location_name": reverse_name,
        "air_quality": air_quality,
        "weather": weather,
        "water_quality": {
            "status": "unavailable",
            "source": "Official drinking-water monitoring required",
            "source_type": "Verified municipal/laboratory data",
            "freshness": "Unavailable",
            "notice": "Coordinates cannot determine local tap or source water quality. No water-quality claim is shown without verified measurements.",
        },
        "water_supply": {
            "status": "unavailable",
            "source": "Municipal water-service or utility records required",
            "source_type": "Verified local field data",
            "freshness": "Unavailable",
            "notice": "Live local water availability and supply cannot be inferred from GPS, weather, or AQI data.",
        },
        "notice": "Demonstration neighborhood risk remains separate from live environmental observations. Water-quality and water-supply measurements are not invented.",
    }


@router.get("/api/neighborhoods/{neighborhood_id}")
async def neighborhood_detail(neighborhood_id:str):
    item=next((n for n in NEIGHBORHOODS if n["id"]==neighborhood_id),None)
    if not item:
        raise HTTPException(status_code=404,detail="Neighborhood not found")
    return {"demonstration":True,"item":item,"factors":[
        {"name":"Demand growth","impact":"High","description":"Demand is above the seasonal baseline."},
        {"name":"Rainfall deficit","impact":"High","description":"Recent rainfall is below the demonstration monthly baseline."},
        {"name":"Supply availability","impact":"Moderate","description":"Available supply is below projected demand."},
    ]}


@router.get("/api/forecast/demand")
async def demand_forecast():
    labels=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    actual=[68.2,69.4,70.1,71.8,72.4,73.1,72.6]
    forecast=[72.6,73.3,74.8,75.4,74.9,76.1,77.0]
    return {"demonstration":True,"daily":actual,"labels":labels,"forecast":forecast,"weekly_total":522.9,"monthly_estimate":2240,"peak_demand":{"day":"Sunday","value":77.0,"unit":"ML/day"},"assumption":"Forecast is a transparent baseline trend, not a calibrated real-world prediction."}


@router.get("/api/forecast/water-stress")
async def stress_forecast():
    horizons=[]
    for hours,label,increment in [(24,"Next 24 hours",2),(168,"Next 7 days",5),(720,"Next 30 days",9)]:
        horizons.append({"horizon":label,"stress_score":min(100,62+increment),"classification":"High" if 62+increment<80 else "Critical","demand":72.6+increment*1.2,"gap":sum(n["demand"]-n["supply"] for n in NEIGHBORHOODS)+increment,"confidence":78-increment//3})
    return {"demonstration":True,"horizons":horizons,"disclaimer":"Projected values use a transparent weighted baseline and are not guaranteed outcomes."}


@router.get("/api/anomalies")
async def anomalies(status:Optional[str]=None):
    items=ANOMALIES
    if status:
        items=[a for a in items if a["status"].lower()==status.lower()]
    return {"demonstration":True,"items":items,"notice":"All entries are suspected anomalies, not confirmed physical leaks."}


@router.patch("/api/anomalies/{anomaly_id}/status")
async def update_anomaly(anomaly_id:str,payload:StatusUpdate):
    item=next((a for a in ANOMALIES if a["id"]==anomaly_id),None)
    if not item: raise HTTPException(status_code=404,detail="Anomaly not found")
    item["status"]=payload.status
    return item


@router.post("/api/reports")
async def create_report(payload:ReportCreate):
    report={"id":f"RPT-{uuid4().hex[:8].upper()}","type":payload.type,"location":payload.location,"description":payload.description,"status":"Submitted","created_at":"2026-12-07 09:44","reporter":"Community resident","attachment_name":payload.attachment_name}
    REPORTS.insert(0,report)
    insert_report(report)
    return report


@router.get("/api/reports")
async def reports(status:Optional[str]=None):
    items=list_reports()
    if not items:
        items=REPORTS
    if status:
        items=[r for r in items if r["status"].lower()==status.lower()]
    return {"total":len(items),"items":items}


@router.patch("/api/reports/{report_id}/status")
async def update_report(report_id:str,payload:StatusUpdate):
    item=update_report_status(report_id,payload.status)
    if item is None:
        item=next((r for r in REPORTS if r["id"]==report_id),None)
        if item is not None:
            item["status"]=payload.status
    if not item: raise HTTPException(status_code=404,detail="Report not found")
    item["status"]=payload.status
    return item


@router.get("/api/recommendations")
async def recommendations():
    return {"demonstration":True,"items":RECOMMENDATIONS}


@router.get("/api/analytics/impact")
async def impact():
    return {"demonstration":True,"estimated_water_saved":184.2,"participation":68,"risk_areas_improved":2,"demand_reduction_percent":7.4,"issues_resolved":11,"community_engagement":1240,"assumptions":"Estimated impact assumes 0.2 ML saved per participating household-week and excludes unverified reports.","labels":["Jul","Aug","Sep","Oct","Nov","Dec"],"water_saved":[18,24,31,38,51,184],"demand":[76.8,75.9,74.8,74.1,73.2,72.6]}


@router.post("/api/assistant/chat")
async def assistant(payload:AssistantRequest):
    history = [turn.model_dump() for turn in payload.history]
    return await answer_water_question(payload.question, history)


@router.post("/api/auth/login")
async def login(payload:LoginRequest):
    role="resident"
    if "admin" in payload.email: role="admin"
    if "infra" in payload.email: role="infrastructure"
    return {"access_token":"demo-session-token","token_type":"bearer","user":{"name":"Demo User","email":payload.email,"role":role}}


@router.get("/api/environment/indicators")
async def environmental_indicators():
    return {
        "demonstration": True,
        "period": "30-day demonstration window",
        "rainfall": {"value": 24.6, "unit": "mm", "trend": "-18%", "baseline": 30},
        "temperature": {"value": 32.4, "unit": "C", "trend": "+1.8 C", "baseline": 30.6},
        "groundwater": {"value": 55.8, "unit": "index", "trend": "-6%", "baseline": 59.4},
        "seasonal_phase": "Dry-season demand pressure",
        "notice": "Environmental indicators are simulated demonstration inputs, not measured real-world observations.",
    }


@router.post("/api/simulator/run")
async def run_future_simulation(payload: FutureSimRequest):
    """Calculate three transparent future scenarios from documented assumptions."""
    baseline_demand = 72.6
    baseline_supply = 66.6

    def calculate(rainfall: float, population: float, demand: float,
                  disruption: float, conservation: float, inspection: float):
        projected_demand = (
            baseline_demand
            * (1 + population / 100)
            * (1 + demand / 100)
        )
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
        classification = "Low" if stress < 40 else "Moderate" if stress < 60 else "High" if stress < 80 else "Critical"
        return {
            "projected_demand": round(demand_after_action, 1),
            "available_supply": round(max(0, supply), 1),
            "gap": round(gap, 1),
            "stress_score": stress,
            "classification": classification,
            "estimated_savings": round(projected_demand - demand_after_action, 1),
        }

    baseline = calculate(0, 2.0, 4.0, 5.0, 0, 0)
    stress = calculate(
        payload.rainfall_change,
        payload.population_growth,
        payload.demand_growth,
        payload.supply_disruption,
        0,
        0,
    )
    resilient = calculate(
        payload.rainfall_change,
        payload.population_growth,
        payload.demand_growth,
        payload.supply_disruption,
        payload.conservation,
        payload.inspections,
    )

    result = {
        "demonstration": True,
        "horizon": "2031 planning simulation",
        "formula_notice": "Demand and supply are scenario calculations using normalized demonstration assumptions. Outputs are not forecasts or guarantees.",
        "inputs": payload.model_dump(),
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
    insert_future_simulation(payload.model_dump(), result)
    return result
