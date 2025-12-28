from pydantic import BaseModel, Field, validator
from typing import List, Optional
from enum import Enum


class SignalSource(str, Enum):
    WEB_SEARCH = "web_search"
    REDDIT = "reddit"
    TRUSTPILOT = "trustpilot"


class SignalSchema(BaseModel):
    """Contract for all signals between Perception → Reasoning"""

    schema_version: str = "2.0"

    text: str = Field(..., min_length=1, max_length=5000)
    source: SignalSource
    credibility_score: float = Field(..., ge=0.0, le=1.0)
    timestamp: str
    metadata: dict = Field(default_factory=dict)

    @validator("text")
    def sanitize_text(cls, v):
        v = v.strip()
        if not v:
            raise ValueError("Signal text cannot be empty")
        return v


class InsightSchema(BaseModel):
    """Contract for Reasoning → Planning"""

    schema_version: str = "2.0"

    category: str
    emotional_tone: Optional[str]
    description: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    evidence_signals: List[str]  # Signal IDs
    reasoning_trace: Optional[str]  # trace_id from reasoning_store

