"""
Test runner for PerceptionAgent.
"""

from agents.perception_agent import PerceptionAgent


def main():
    print("\n" + "="*60)
    print("🧪 Testing Perception Agent")
    print("="*60 + "\n")
    
    agent = PerceptionAgent(brand_name="TestBrand")
    signals = agent.process()
    
    print(f"✓ Collected {len(signals)} signals\n")
    
    for i, signal in enumerate(signals, 1):
        print(f"{i}. [{signal.source}] (confidence: {signal.confidence:.0%})")
        print(f"   Raw: {signal.raw_text}")
        print(f"   Cleaned: {signal.text}\n")


if __name__ == "__main__":
    main()

