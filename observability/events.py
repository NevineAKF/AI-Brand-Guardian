from pydantic import BaseModel
from enum import Enum
from typing import Dict
from datetime import datetime


class EventType(str, Enum):
    ANALYSIS_STARTED = "analysis.started"
    AGENT_EXECUTED = "agent.executed"
    LLM_CALLED = "llm.called"
    ERROR_OCCURRED = "error.occurred"


class BaseEvent(BaseModel):
    event_type: EventType
    trace_id: str
    timestamp: str = datetime.utcnow().isoformat()
    metadata: Dict = {}


class AnalysisEvent(BaseEvent):
    brand_name: str


class AgentExecutionEvent(BaseEvent):
    event_type: EventType = EventType.AGENT_EXECUTED
    agent_name: str
    duration_ms: float
    input_size: int
    output_size: int
    success: bool

