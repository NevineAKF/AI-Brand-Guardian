"""
Test runner for ActionAgent.
"""

from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent
from agents.planning_agent import PlanningAgent
from agents.action_agent import ActionAgent


def main():
    print("\n" + "="*60)
    print("🧪 Testing Action Agent")
    print("="*60 + "\n")
    
    perception = PerceptionAgent("TestBrand")
    signals = perception.process()
    
    reasoning = ReasoningAgent("TestBrand")
    insights = reasoning.process(signals)
    
    planning = PlanningAgent("TestBrand")
    plans = planning.process(insights)
    
    action = ActionAgent("TestBrand")
    actions = action.process(plans)
    
    print(f"✓ Generated {len(actions)} actions\n")
    
    for i, action_item in enumerate(actions, 1):
        print(f"{i}. {action_item.title}")
        print(f"   Type: {action_item.action_type.value}")
        print(f"   Owner: {action_item.owner} | Timeline: {action_item.timeline}")
        print(f"   Steps: {len(action_item.implementation_steps)} steps")
        print()


if __name__ == "__main__":
    main()