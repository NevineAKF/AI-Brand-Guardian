import json
from typing import Dict, List

from crewai import Crew
from agents.crewai_pipeline.crew_tasks import build_tasks


def _safe_json_load(s: str):
    try:
        return json.loads(s)
    except Exception:
        return []


def _get_task_output(task):
    try:
        if hasattr(task, 'output') and task.output:
            return task.output.raw or ""
        return ""
    except Exception:
        return ""


def run_brand_guardian_crew(
    brand_name: str,
    use_web_search: bool = False
) -> Dict[str, List]:
    """
    Run the Brand Guardian Crew and track execution with Langfuse.
    """
    from core.langfuse_config import track_crewai_execution

    # Build tasks
    tasks = build_tasks(brand_name, use_web_search)

    crew = Crew(
        agents=[t.agent for t in tasks],
        tasks=tasks,
        verbose=True,
    )

    # Execute crew
    crew.kickoff()

    # Extract outputs
    signals_json = _get_task_output(tasks[0])
    insights_json = _get_task_output(tasks[1])
    plans_json = _get_task_output(tasks[2])
    actions_json = _get_task_output(tasks[3])

    results = {
        "signals": _safe_json_load(signals_json),
        "insights": _safe_json_load(insights_json),
        "plans": _safe_json_load(plans_json),
        "actions": _safe_json_load(actions_json),
    }

    # Track with Langfuse
    track_crewai_execution(
        brand_name=brand_name,
        use_web_search=use_web_search,
        results=results,
    )

    return results

