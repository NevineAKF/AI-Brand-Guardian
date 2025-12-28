"""
DEPRECATED.
Coordinator is disabled.

DO NOT USE THIS FILE.
CrewAI is the single source of truth.
"""

class BrandGuardianCoordinator:
    def __init__(self, *args, **kwargs):
        raise RuntimeError(
            "BrandGuardianCoordinator is deprecated. "
            "Use run_brand_guardian_crew() from agents/crewai_pipeline/crew_runner.py"
        )



