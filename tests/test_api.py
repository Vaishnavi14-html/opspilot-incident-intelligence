from fastapi.testclient import TestClient
from opspilot.api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analyze_correlates_error_events():
    response = client.post("/v1/incidents/analyze", json={
        "events": [
            {"timestamp": "2026-12-06T10:00:00Z", "service": "checkout",
             "level": "ERROR", "message": "upstream timeout", "trace_id": "t-1"},
            {"timestamp": "2026-12-06T10:01:00Z", "service": "checkout",
             "level": "ERROR", "message": "upstream timeout", "trace_id": "t-2"},
            {"timestamp": "2026-12-06T10:02:00Z", "service": "checkout",
             "level": "INFO", "message": "request complete"},
        ]
    })
    assert response.status_code == 200
    body = response.json()
    assert body["incident_count"] == 1
    assert body["incidents"][0]["event_count"] == 2
    assert body["analysis_mode"] == "deterministic_rules"
