# Architecture — v0.1

OpsPilot is a deterministic, local-first incident analysis API.

1. **Ingestion contract:** callers submit structured log events with timestamp, service, level, message, and optional trace ID.
2. **Correlation engine:** error and critical events are grouped by service and normalized message signature; the output includes first/last seen and related trace IDs.
3. **Triage rules:** keyword-based rules map known signatures to explicit operator checks.
4. **Timeline:** all supplied events are returned in chronological order.

```mermaid
flowchart TD
  A[Structured log events] --> B[FastAPI validation]
  B --> C[Signature correlation]
  C --> D[Incident summaries]
  C --> E[Rule-based triage]
  B --> F[Chronological timeline]
  D --> G[JSON incident report]
  E --> G
  F --> G
```

## Boundaries

- No logs are persisted.
- No external LLM or machine-learning model is used.
- No automatic remediation or infrastructure changes occur.
- Correlation is based on service and normalized message text; it is not causal root-cause proof.
