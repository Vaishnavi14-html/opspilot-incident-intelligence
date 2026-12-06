from datetime import datetime, timezone

from opspilot.engines.correlation import build_timeline, correlate_events
from opspilot.models import LogEvent, LogLevel


def event(minute, message, level=LogLevel.error, trace_id=None):
    return LogEvent(
        timestamp=datetime(2026, 12, 6, 10, minute, tzinfo=timezone.utc),
        service="payments-api",
        level=level,
        message=message,
        trace_id=trace_id,
    )


def test_groups_repeated_error_signatures_and_orders_incidents():
    events = [
        event(2, "Database connection refused", trace_id="trace-a"),
        event(1, "database connection refused", level=LogLevel.critical, trace_id="trace-b"),
        event(3, "Request timeout"),
        event(4, "Request succeeded", level=LogLevel.info),
    ]
    incidents = correlate_events(events)
    assert incidents[0]["event_count"] == 2
    assert incidents[0]["severity"] == "critical"
    assert incidents[0]["trace_ids"] == ["trace-a", "trace-b"]
    assert len(incidents) == 2


def test_timeline_is_chronological():
    events = [event(2, "second"), event(1, "first")]
    assert [item["message"] for item in build_timeline(events)] == ["first", "second"]
