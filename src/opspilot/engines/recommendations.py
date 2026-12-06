RULES = [
    (("connection refused", "connection reset", "upstream unavailable"),
     "Check dependency availability, service discovery, network policies, and recent endpoint changes."),
    (("timeout", "deadline exceeded", "read timed out"),
     "Inspect dependency latency, request deadlines, connection pools, and saturation signals."),
    (("out of memory", "oomkilled", "memory limit"),
     "Inspect memory working-set trends, container limits, recent deployments, and memory leaks."),
    (("too many requests", "rate limit", "http 429"),
     "Review caller retry behavior, rate-limit quotas, backoff policy, and traffic spikes."),
    (("permission denied", "access denied", "unauthorized"),
     "Validate service identity, role bindings, token expiry, and least-privilege policy changes."),
]


def recommend_next_checks(signature: str) -> list[str]:
    """Map observed text signatures to explainable operator checks; no LLM inference."""
    normalized = signature.lower()
    for keywords, recommendation in RULES:
        if any(keyword in normalized for keyword in keywords):
            return [recommendation]
    return ["Correlate this signature with recent deployments, dependency health, and surrounding trace/log context."]
