from fastapi import FastAPI

from opspilot.engines.correlation import build_timeline, correlate_events
from opspilot.engines.recommendations import recommend_next_checks
from opspilot.models import AnalyzeLogsRequest

app = FastAPI(
    title="OpsPilot Incident Intelligence API",
    version="0.1.0",
    description="Explainable log correlation and incident triage. No autonomous remediation.",
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "opspilot-api"}


@app.post("/v1/incidents/analyze", tags=["incident-intelligence"])
def analyze(request: AnalyzeLogsRequest) -> dict:
    incidents = correlate_events(request.events)
    for incident in incidents:
        incident["recommended_checks"] = recommend_next_checks(incident["signature"])
    return {
        "event_count": len(request.events),
        "error_event_count": sum(event.level.value in {"ERROR", "CRITICAL"} for event in request.events),
        "incident_count": len(incidents),
        "incidents": incidents,
        "timeline": build_timeline(request.events),
        "analysis_mode": "deterministic_rules",
    }
