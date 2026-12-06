from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class LogLevel(str, Enum):
    debug = "DEBUG"
    info = "INFO"
    warning = "WARNING"
    error = "ERROR"
    critical = "CRITICAL"


class LogEvent(BaseModel):
    timestamp: datetime
    service: str = Field(min_length=1, max_length=100)
    level: LogLevel
    message: str = Field(min_length=1, max_length=4000)
    trace_id: str | None = Field(default=None, max_length=128)


class AnalyzeLogsRequest(BaseModel):
    events: list[LogEvent] = Field(min_length=1, max_length=5000)
