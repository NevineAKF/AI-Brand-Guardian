# ============================================================================
# FILE: agents/action_agent.py
# ============================================================================
"""
Action Agent - Generates concrete executable actions from plans.
"""

from dataclasses import dataclass
from typing import List
from enum import Enum

from agents.planning_agent import Plan


class ActionType(Enum):
    PRODUCT_IMPROVEMENT = "product_improvement"
    MESSAGING_CHANGE = "messaging_change"
    PROCESS_OPTIMIZATION = "process_optimization"
    CUSTOMER_COMMUNICATION = "customer_communication"
    MARKETING_CAMPAIGN = "marketing_campaign"


@dataclass(frozen=True)
class Action:
    """Concrete executable action."""
    action_type: ActionType
    title: str
    description: str
    owner: str
    timeline: str
    resources_needed: List[str]
    implementation_steps: List[str]


class ActionAgent:
    """Converts strategic plans into concrete executable actions."""
    
    def __init__(self, brand_name: str):
        self.brand_name = brand_name
    
    def build_actions_from_plan(self, plan: Plan) -> List[Action]:
        """Generate specific actions for a plan."""
        
        action_mapping = {
            "Operations & Logistics": [
                Action(
                    action_type=ActionType.PROCESS_OPTIMIZATION,
                    title="Implement Delivery Speed Optimization",
                    description="Audit and optimize entire delivery pipeline to reduce delays",
                    owner="Operations Director",
                    timeline="30-60 days",
                    resources_needed=["Logistics team", "Analytics tools", "Budget for faster shipping"],
                    implementation_steps=[
                        "Conduct delivery time audit across all regions",
                        "Identify bottlenecks in fulfillment process",
                        "Negotiate with faster shipping partners",
                        "Implement real-time tracking system",
                        "Set new SLA targets and monitor weekly"
                    ]
                ),
                Action(
                    action_type=ActionType.CUSTOMER_COMMUNICATION,
                    title="Proactive Delivery Communication Campaign",
                    description="Set clear expectations about delivery times upfront",
                    owner="Customer Success Manager",
                    timeline="14 days",
                    resources_needed=["Email templates", "Website updates", "Customer support training"],
                    implementation_steps=[
                        "Create delivery expectation setting content",
                        "Update product pages with realistic timelines",
                        "Send proactive shipping updates via email/SMS",
                        "Train support team on managing delivery expectations"
                    ]
                )
            ],
            
            "Customer Experience": [
                Action(
                    action_type=ActionType.MARKETING_CAMPAIGN,
                    title="Amplify Customer Support Excellence",
                    description="Highlight strong customer support in marketing and social proof",
                    owner="Marketing Director",
                    timeline="21 days",
                    resources_needed=["Marketing budget", "Design resources", "Content writers"],
                    implementation_steps=[
                        "Collect customer support testimonials",
                        "Create case studies of problem resolution",
                        "Feature support team in social media content",
                        "Add support responsiveness to key selling points",
                        "Launch 'Our Support Promise' campaign"
                    ]
                )
            ],
            
            "Pricing & Value Communication": [
                Action(
                    action_type=ActionType.MESSAGING_CHANGE,
                    title="Pricing Transparency Overhaul",
                    description="Redesign pricing page to eliminate confusion and highlight value",
                    owner="Product Marketing Manager",
                    timeline="30 days",
                    resources_needed=["UX designer", "Copywriter", "A/B testing tools"],
                    implementation_steps=[
                        "Conduct user testing on current pricing page",
                        "Simplify pricing tiers and naming",
                        "Add value calculators and ROI examples",
                        "Create comparison tables with clear differentiation",
                        "Add FAQ addressing common pricing questions",
                        "A/B test new design for conversion improvement"
                    ]
                ),
                Action(
                    action_type=ActionType.PRODUCT_IMPROVEMENT,
                    title="Implement Value-Based Pricing Anchors",
                    description="Add contextual value demonstrations throughout purchase journey",
                    owner="Product Manager",
                    timeline="45 days",
                    resources_needed=["Development team", "Analytics setup"],
                    implementation_steps=[
                        "Identify key value metrics for each tier",
                        "Add real-time value indicators in product",
                        "Create onboarding that demonstrates ROI",
                        "Implement usage-based value tracking"
                    ]
                )
            ],
            
            "Product Quality & Messaging": [
                Action(
                    action_type=ActionType.PRODUCT_IMPROVEMENT,
                    title="Quality Assurance Enhancement",
                    description="Strengthen quality control processes to address perception issues",
                    owner="Head of Quality",
                    timeline="60-90 days",
                    resources_needed=["QA team expansion", "Testing infrastructure", "Quality metrics tools"],
                    implementation_steps=[
                        "Audit current quality control processes",
                        "Implement additional quality checkpoints",
                        "Establish quality metrics dashboard",
                        "Create customer feedback loop into QA",
                        "Train team on new quality standards"
                    ]
                )
            ],
        }
        
        return action_mapping.get(plan.focus_area, [
            Action(
                action_type=ActionType.CUSTOMER_COMMUNICATION,
                title=f"Address {plan.focus_area} Perception",
                description=f"Take action on: {plan.objective}",
                owner="Brand Manager",
                timeline="30 days",
                resources_needed=["Cross-functional team"],
                implementation_steps=["Assess current state", "Develop strategy", "Execute improvements"]
            )
        ])
    
    def process(self, plans: List[Plan]) -> List[Action]:
        """Convert all plans into executable actions."""
        actions: List[Action] = []
        
        for plan in plans:
            plan_actions = self.build_actions_from_plan(plan)
            actions.extend(plan_actions)
        
        return actions