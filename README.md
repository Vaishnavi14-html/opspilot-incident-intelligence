# OpsPilot — Incident Intelligence & Root-Cause Assistant

OpsPilot is a local-first incident triage API that turns structured application logs into grouped error signals, chronological timelines, trace references, and explainable next-step recommendations.

> **Status: v0.1 foundation.** This version uses deterministic correlation and keyword rules. It does not use an LLM, train an anomaly model, persist logs, prove causal root cause, or perform automated remediation.

## Implemented

- FastAPI endpoint for structured log-batch analysis
- Pydantic validation for timestamps, service names, levels, messages, and trace IDs
- Error/critical event grouping by service and normalized signature
- Incident summaries with event count, severity, first/last seen, and trace IDs
- Chronological event timeline
- Explainable triage rules for timeouts, connection failures, memory pressure, rate limits, and authorization errors
- Unit/API tests, synthetic sample data, Dockerfile, and GitHub Actions CI

## Stack

Python 3.11+, FastAPI, Pydantic, pytest, Docker, GitHub Actions.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn opspilot.api:app --app-dir src --reload
```

- Health: http://127.0.0.1:8000/health
- API docs: http://127.0.0.1:8000/docs
- Tests: `python -m pytest`

## Analyze sample logs

POST `/v1/incidents/analyze` with the JSON array from `data/sample_logs.json` inside an `events` property.

## Engineering boundaries

Recommendations are operator investigation prompts, not confirmed root causes. The system never executes remediation. Do not submit secrets, personal data, or production logs without an approved data-handling and retention design.

See [architecture](docs/architecture.md) for the data flow and current limitations.
