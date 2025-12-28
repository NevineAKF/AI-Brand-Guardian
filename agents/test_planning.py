"""
Test runner for PlanningAgent.
"""

from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent
from agents.planning_agent import PlanningAgent


def main():
    print("\n" + "="*60)
    print("🧪 Testing Planning Agent")
    print("="*60 + "\n")
    
    perception = PerceptionAgent("TestBrand")
    signals = perception.process()
    
    reasoning = ReasoningAgent("TestBrand")
    insights = reasoning.process(signals)
    
    planning = PlanningAgent("TestBrand")
    plans = planning.process(insights)
    
    print(f"✓ Generated {len(plans)} plans\n")
    
    for i, plan in enumerate(plans, 1):
        print(f"{i}. [{plan.priority.name}] {plan.focus_area}")
        print(f"   Objective: {plan.objective}")
        print(f"   Expected Impact: {plan.expected_impact}")
        print(f"   Metrics: {', '.join(plan.success_metrics[:2])}")
        print()


if __name__ == "__main__":
    main()