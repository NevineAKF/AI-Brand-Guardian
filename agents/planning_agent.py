# ============================================================================
# FILE: agents/planning_agent.py
# ============================================================================
"""
Planning Agent - Converts insights into strategic plans.
"""

from dataclasses import dataclass
from typing import List
from enum import Enum

from agents.reasoning_agent import Insight



# ----------------------------------------------------------------------------
class PriorityLevel(Enum):
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4



# ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Plan:
    focus_area: str
    objective: str
    rationale: str
    priority: str            
    expected_impact: str
    success_metrics: List[str]


# ----------------------------------------------------------------------------
# Planning Agent
# ----------------------------------------------------------------------------
class PlanningAgent:
    """Transforms insights into actionable strategic plans."""

    def __init__(self, brand_name: str):
        self.brand_name = brand_name

    # ------------------------------------------------------------------------
    def build_plan_from_insight(self, insight: Insight) -> Plan:
        """Map insight to strategic plan."""

        base_priority = self._calculate_priority(insight)

        category_mapping = {

            "pricing_uncertainty": Plan(
                focus_area="Pricing & Value Communication",
                objective="Clarify pricing structure and strengthen value proposition",
                rationale=insight.description,
                priority=PriorityLevel.HIGH.name,
                expected_impact="Reduce cart abandonment and improve conversion",
                success_metrics=[
                    "Cart abandonment rate",
                    "Pricing page engagement",
                    "Pricing-related support tickets"
                ]
            ),

            "service_strength": Plan(
                focus_area="Customer Experience",
                objective="Amplify strong customer support perception",
                rationale=insight.description,
                priority=PriorityLevel.MEDIUM.name,
                expected_impact="Increase referrals and brand loyalty",
                success_metrics=[
                    "NPS score",
                    "Support mentions in reviews",
                    "Customer retention rate"
                ]
            ),

            "quality_perception": Plan(
                focus_area="Product Quality & Messaging",
                objective="Reinforce quality standards and messaging",
                rationale=insight.description,
                priority=(
                    PriorityLevel.HIGH.name
                    if insight.sentiment == "negative"
                    else PriorityLevel.MEDIUM.name
                ),
                expected_impact="Improve trust and reduce quality complaints",
                success_metrics=[
                    "Quality-related reviews",
                    "Repeat purchase rate",
                    "Return rate"
                ]
            ),

            "expectation_violation": Plan(
                focus_area="Expectation Management",
                objective="Align customer expectations with real experience",
                rationale=insight.description,
                priority=base_priority.name,
                expected_impact="Reduce dissatisfaction and negative sentiment",
                success_metrics=[
                    "Expectation gap score",
                    "Sentiment improvement",
                    "CSAT delta"
                ]
            ),
        }

        return category_mapping.get(
            insight.category,
            Plan(
                focus_area="Brand Monitoring",
                objective="Monitor emerging perception trends",
                rationale=insight.description,
                priority=PriorityLevel.LOW.name,
                expected_impact="Early detection of perception shifts",
                success_metrics=[
                    "Signal volume",
                    "Sentiment trend",
                    "Topic emergence"
                ]
            )
        )

    # ------------------------------------------------------------------------
    def _calculate_priority(self, insight: Insight) -> PriorityLevel:
        """Calculate internal priority score."""

        score = 0

        if insight.confidence > 0.85:
            score += 3
        elif insight.confidence > 0.7:
            score += 2
        else:
            score += 1

        if insight.sentiment == "negative":
            score += 2
        elif insight.sentiment == "mixed":
            score += 1

        if score >= 5:
            return PriorityLevel.CRITICAL
        elif score >= 4:
            return PriorityLevel.HIGH
        elif score >= 2:
            return PriorityLevel.MEDIUM
        else:
            return PriorityLevel.LOW

    # ------------------------------------------------------------------------
    def process(self, insights: List[Insight]) -> List[Plan]:
        """Convert insights into prioritized plans."""

        plans: List[Plan] = [
            self.build_plan_from_insight(insight)
            for insight in insights
        ]

        priority_order = {
            "CRITICAL": 1,
            "HIGH": 2,
            "MEDIUM": 3,
            "LOW": 4,
        }

        plans.sort(key=lambda p: priority_order[p.priority])

        return plans
