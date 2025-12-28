"""
Test runner for full coordinator pipeline.
"""

from agents.coordinator import BrandGuardianCoordinator


def main():
    print("\n" + "="*60)
    print("🧪 Testing Complete Pipeline")
    print("="*60 + "\n")
    
    coordinator = BrandGuardianCoordinator(brand_name="TestBrand")
    results = coordinator.run()
    
    # Print summary
    print("\n📊 Pipeline Results:")
    print(f"   Signals: {len(results['signals'])}")
    print(f"   Insights: {len(results['insights'])}")
    print(f"   Plans: {len(results['plans'])}")
    print(f"   Actions: {len(results['actions'])}")
    
    # Generate report
    report = coordinator.generate_report(results)
    print("\n" + report)


if __name__ == "__main__":
    main()

