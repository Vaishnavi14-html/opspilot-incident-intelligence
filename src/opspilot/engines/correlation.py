from collections import defaultdict
from typing import Iterable

from opspilot.models import LogEvent, LogLevel


def correlate_events(events: Iterable[LogEvent]) -> list[dict]:
    """Group error-level events by service and a normalized message signature."""
    grouped: dict[tuple[str, str], list[LogEvent]] = defaultdict(list)
    for event in events:
        if event.level in {LogLevel.error, LogLevel.critical}:
            signature = " ".join(event.message.lower().split())[:160]
            grouped[(event.service, signature)].append(event)

    incidents = []
    for (service, signature), items in grouped.items():
        ordered = sorted(items, key=lambda item: item.timestamp)
        traces = sorted({item.trace_id for item in items if item.trace_id})
        incidents.append({
            "service": service,
            "signature": signature,
            "event_count": len(items),
            "first_seen": ordered[0].timestamp.isoformat(),
            "last_seen": ordered[-1].timestamp.isoformat(),
            "trace_ids": traces[:20],
            "severity": "critical" if any(x.level == LogLevel.critical for x in items) else "error",
        })
    return sorted(incidents, key=lambda item: (item["severity"] != "critical", -item["event_count"]))


def build_timeline(events: Iterable[LogEvent]) -> list[dict]:
    """Return a stable chronological timeline without mutating source events."""
    return [
        {
            "timestamp": event.timestamp.isoformat(),
            "service": event.service,
            "level": event.level.value,
            "message": event.message,
            "trace_id": event.trace_id,
        }
        for event in sorted(events, key=lambda item: item.timestamp)
    ]
