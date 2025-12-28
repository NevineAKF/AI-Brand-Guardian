from typing import List, Dict, Optional
from dataclasses import dataclass, field
from datetime import datetime
import uuid


# -----------------------------
# Reasoning Step
# -----------------------------
@dataclass
class ReasoningStep:
    step_number: int
    description: str
    input_tokens: List[str]
    output: str
    confidence: float


# -----------------------------
# Full Reasoning Trace
# -----------------------------
@dataclass
class ReasoningTrace:
    trace_id: str
    brand_name: str
    timestamp: str
    agent_name: str
    input_data: Dict
    reasoning_steps: List[ReasoningStep]
    output_data: Dict


# -----------------------------
# Reasoning Store (In-Memory)
# -----------------------------
class ReasoningStore:
    """
    Persistent interface for storing and retrieving reasoning traces.
    This implementation is in-memory.
    Can later be swapped with DB / file storage.
    """

    def __init__(self):
        self._store: Dict[str, ReasoningTrace] = {}

    def save_trace(self, trace: ReasoningTrace) -> str:
        if not trace.trace_id:
            trace.trace_id = str(uuid.uuid4())

        self._store[trace.trace_id] = trace
        return trace.trace_id

    def get_trace(self, trace_id: str) -> Optional[ReasoningTrace]:
        return self._store.get(trace_id)

    def query_traces(
        self,
        brand_name: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> List[ReasoningTrace]:

        results = list(self._store.values())

        if brand_name:
            results = [t for t in results if t.brand_name == brand_name]

        if start_date:
            results = [t for t in results if t.timestamp >= start_date]

        if end_date:
            results = [t for t in results if t.timestamp <= end_date]

        return results
