"""
Main entry point for AI Brand Guardian system (CrewAI mode only).
"""

import sys
from agents.crewai_pipeline.crew_runner import run_brand_guardian_crew


def main():
    use_web_search = "--web" in sys.argv or "--real" in sys.argv
    brand_name = "TestBrand"

    results = run_brand_guardian_crew(brand_name=brand_name, use_web_search=use_web_search)
    print(results)


if __name__ == "__main__":
    main()
