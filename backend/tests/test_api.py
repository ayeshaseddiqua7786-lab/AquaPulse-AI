import sys
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import app


class AquaPulseApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_health_and_demo_mode(self):
        response = self.client.get("/health")
        assert response.status_code == 200
        body = response.json()
        assert body["status"] == "ok"
        assert body["demonstration_mode"] is True

    def test_dashboard_and_neighborhoods(self):
        dashboard = self.client.get("/api/dashboard/overview")
        assert dashboard.status_code == 200
        assert dashboard.json()["demonstration_notice"]

        neighborhoods = self.client.get("/api/neighborhoods")
        assert neighborhoods.status_code == 200
        assert neighborhoods.json()["total"] == 5

        detail = self.client.get("/api/neighborhoods/riverside")
        assert detail.status_code == 200
        assert detail.json()["item"]["risk"] == 82

    def test_forecast_integrity(self):
        demand = self.client.get("/api/forecast/demand")
        stress = self.client.get("/api/forecast/water-stress")
        assert demand.status_code == 200
        assert stress.status_code == 200
        assert len(stress.json()["horizons"]) == 3
        assert demand.json()["demonstration"] is True

    def test_anomaly_and_report_workflows(self):
        anomalies = self.client.get("/api/anomalies")
        assert anomalies.status_code == 200
        assert len(anomalies.json()["items"]) >= 1

        updated = self.client.patch(
            "/api/anomalies/AQP-1042",
            json={"status": "Resolved"},
        )
        assert updated.status_code == 404

        updated = self.client.patch(
            "/api/anomalies/AQP-1042/status",
            json={"status": "Resolved"},
        )
        assert updated.status_code == 200

        submitted = self.client.post(
            "/api/reports",
            json={
                "type": "Suspected leakage",
                "location": "Riverside Test Street",
                "description": "Visible pooling near the curb for several hours.",
            },
        )
        assert submitted.status_code == 200
        report_id = submitted.json()["id"]
        status_update = self.client.patch(
            f"/api/reports/{report_id}/status",
            json={"status": "Under Review"},
        )
        assert status_update.status_code == 200

    def test_assistant_and_recommendations(self):
        with patch("app.services.water_assistant.get_settings") as get_settings:
            get_settings.return_value = SimpleNamespace(is_live_ai_enabled=False)
            assistant = self.client.post(
                "/api/assistant/chat",
                json={"question": "Which neighborhood has the highest predicted stress?"},
            )
        assert assistant.status_code == 200
        assert "Riverside" in assistant.json()["answer"]
        assert assistant.json()["mode"] == "deterministic_fallback"

        recommendations = self.client.get("/api/recommendations")
        assert recommendations.status_code == 200
        assert len(recommendations.json()["items"]) >= 3

    def test_assistant_uses_configured_ai_provider(self):
        with (
            patch("app.services.water_assistant.get_settings") as get_settings,
            patch(
                "app.services.water_assistant._call_llm",
                new_callable=AsyncMock,
            ) as call_llm,
        ):
            get_settings.return_value = SimpleNamespace(
                is_live_ai_enabled=True,
                llm_provider="openai",
                llm_model="gpt-test",
            )
            call_llm.return_value = ("Grounded provider answer", None)
            response = self.client.post(
                "/api/assistant/chat",
                json={"question": "How can we reduce water stress?"},
            )

        assert response.status_code == 200
        assert response.json()["answer"] == "Grounded provider answer"
        assert response.json()["mode"] == "live_ai"
        call_llm.assert_awaited_once()

    def test_assistant_fallback_uses_conversation_history(self):
        with patch("app.services.water_assistant.get_settings") as get_settings:
            get_settings.return_value = SimpleNamespace(is_live_ai_enabled=False)
            response = self.client.post(
                "/api/assistant/chat",
                json={
                    "question": "What about its rainfall?",
                    "history": [
                        {"role": "user", "content": "How is Riverside doing?"}
                    ],
                },
            )

        assert response.status_code == 200
        assert "Riverside" in response.json()["answer"]
        assert "18 mm" in response.json()["answer"]

    def test_future_simulation_and_environment(self):
        environment = self.client.get("/api/environment/indicators")
        assert environment.status_code == 200
        assert environment.json()["demonstration"] is True

        simulation = self.client.post(
            "/api/simulator/run",
            json={
                "rainfall_change": -20,
                "population_growth": 10,
                "demand_growth": 15,
                "supply_disruption": 12,
                "conservation": 15,
                "inspections": 70,
            },
        )
        assert simulation.status_code == 200
        body = simulation.json()
        scenarios = body["scenarios"]
        assert set(scenarios) == {"baseline", "stress", "resilient"}
        assert scenarios["resilient"]["stress_score"] < scenarios["stress"]["stress_score"]
        assert scenarios["resilient"]["gap"] < scenarios["stress"]["gap"]

    def test_nearby_discovery_validation_and_sources(self):
        nearby = self.client.get(
            "/api/nearby",
            params={"latitude": 28.6139, "longitude": 77.2090, "radius_km": 5},
        )
        assert nearby.status_code == 200
        body = nearby.json()
        assert body["demonstration"] is True
        assert body["total"] >= 1
        assert all(item["distance_km"] <= 5 for item in body["items"])
        assert all(item["data_status"] == "demonstration_estimate" for item in body["items"])

        invalid = self.client.get(
            "/api/nearby",
            params={"latitude": 91, "longitude": 77.2090, "radius_km": 5},
        )
        assert invalid.status_code == 422

        sources = self.client.get("/api/nearby/sources")
        assert sources.status_code == 200
        assert len(sources.json()["sources"]) >= 3


if __name__ == "__main__":
    unittest.main()
