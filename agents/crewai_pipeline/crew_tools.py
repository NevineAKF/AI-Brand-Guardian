"""
CrewAI Tools - CORRECT VERSION FOR CREWAI 0.60.0
Uses the actual BaseTool import path that works.
"""

import json
from typing import List, Optional, Type, Any
from pydantic import BaseModel, Field

# Import from the tools submodule where BaseTool actually lives
from crewai.tools.base_tool import BaseTool

from agents.perception_agent import PerceptionAgent, Signal
from agents.reasoning_agent import ReasoningAgent, Insight
from agents.planning_agent import PlanningAgent, Plan
from agents.action_agent import ActionAgent, Action
from core.web_search import build_web_search_client, WebSearchClient


# ============================================================================
# INPUT SCHEMAS
# ============================================================================

class CollectSignalsInput(BaseModel):
    """Input schema for collect_signals tool."""
    brand_name: str = Field(..., description="Brand name to analyze")
    use_web_search: bool = Field(False, description="Whether to use web search")


class ExtractInsightsInput(BaseModel):
    """Input schema for extract_insights tool."""
    brand_name: str = Field(..., description="Brand name")
    signals_json: str = Field(..., description="JSON string of signals")


class CreatePlansInput(BaseModel):
    """Input schema for create_plans tool."""
    brand_name: str = Field(..., description="Brand name")
    insights_json: str = Field(..., description="JSON string of insights")


class GenerateActionsInput(BaseModel):
    """Input schema for generate_actions tool."""
    brand_name: str = Field(..., description="Brand name")
    plans_json: str = Field(..., description="JSON string of plans")


# ============================================================================
# TOOL IMPLEMENTATIONS
# ============================================================================

class CollectSignalsTool(BaseTool):
    name: str = "Collect Brand Signals"
    description: str = (
        "Collects brand perception signals from multiple sources including "
        "web search, reviews, social media, and forums. Returns JSON list of signals."
    )
    args_schema: Type[BaseModel] = CollectSignalsInput

    def _run(self, brand_name: str, use_web_search: bool = False) -> str:
        web_client: Optional[WebSearchClient] = None

        if use_web_search:
            try:
                web_client = build_web_search_client()
            except Exception:
                web_client = None

        perception = PerceptionAgent(brand_name, use_web_search, web_client)
        signals: List[Signal] = perception.process() or []

        return json.dumps([s.__dict__ for s in signals], ensure_ascii=False)


class ExtractInsightsTool(BaseTool):
    name: str = "Extract Insights from Signals"
    description: str = (
        "Analyzes signals to extract cognitive insights about brand perception, "
        "beliefs, emotions, and expectations. Returns JSON list of insights."
    )
    args_schema: Type[BaseModel] = ExtractInsightsInput

    def _run(self, brand_name: str, signals_json: str) -> str:
        signals_data = json.loads(signals_json) if signals_json else []
        signals = [Signal(**s) for s in signals_data]

        reasoning = ReasoningAgent(brand_name)
        insights: List[Insight] = reasoning.process(signals) or []

        return json.dumps([i.__dict__ for i in insights], ensure_ascii=False)


class CreatePlansTool(BaseTool):
    name: str = "Create Strategic Plans"
    description: str = (
        "Creates strategic plans to address insights and improve brand perception. "
        "Returns JSON list of plans."
    )
    args_schema: Type[BaseModel] = CreatePlansInput

    def _run(self, brand_name: str, insights_json: str) -> str:
        insights_data = json.loads(insights_json) if insights_json else []
        insights = [Insight(**i) for i in insights_data]

        planning = PlanningAgent(brand_name)
        plans: List[Plan] = planning.process(insights) or []

        return json.dumps([p.__dict__ for p in plans], ensure_ascii=False)


class GenerateActionsTool(BaseTool):
    name: str = "Generate Actions from Plans"
    description: str = (
        "Generates concrete, measurable actions from strategic plans with "
        "clear ownership and timelines. Returns JSON list of actions."
    )
    args_schema: Type[BaseModel] = GenerateActionsInput

    def _run(self, brand_name: str, plans_json: str) -> str:
        plans_data = json.loads(plans_json) if plans_json else []
        plans = [Plan(**p) for p in plans_data]

        action_agent = ActionAgent(brand_name)
        actions: List[Action] = action_agent.process(plans) or []

        # ✅ FIX: Properly serialize Action objects with enums
        def action_to_dict(action):
            result = action.__dict__.copy()
            # Convert ActionType enum to string
            if hasattr(action, 'action_type') and hasattr(action.action_type, 'value'):
                result['action_type'] = action.action_type.value
            return result

        return json.dumps([action_to_dict(a) for a in actions], ensure_ascii=False)


# ============================================================================
# TOOL INSTANCES (used by agents)
# ============================================================================

collect_signals_tool = CollectSignalsTool()
extract_insights_tool = ExtractInsightsTool()
create_plans_tool = CreatePlansTool()
generate_actions_tool = GenerateActionsTool()