"""
Test runner for ReasoningAgent.
"""

from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent


def main():
    print("\n" + "="*60)
    print("🧪 Testing Reasoning Agent")
    print("="*60 + "\n")
    
    # Get signals
    perception = PerceptionAgent(brand_name="TestBrand")
    signals = perception.process()
    
    # Process insights
    reasoning = ReasoningAgent(brand_name="TestBrand")
    insights = reasoning.process(signals)
    
    print(f"✓ Generated {len(insights)} insights\n")
    
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight.category.replace('_', ' ').title()}")
        print(f"   Description: {insight.description}")
        print(f"   Sentiment: {insight.sentiment} | Confidence: {insight.confidence:.0%}")
        if insight.implicit_beliefs:
            print(f"   Beliefs: {', '.join(insight.implicit_beliefs)}")
        print()


if __name__ == "__main__":
    main()



