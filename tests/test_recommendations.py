from opspilot.engines.recommendations import recommend_next_checks


def test_timeout_signature_returns_relevant_operator_checks():
    result = recommend_next_checks("gateway deadline exceeded")
    assert "dependency latency" in result[0]


def test_unknown_signature_uses_safe_fallback():
    result = recommend_next_checks("unexpected subsystem exception")
    assert "recent deployments" in result[0]
