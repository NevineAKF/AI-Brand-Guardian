from crewai import Task
from agents.crewai_pipeline.crew_agents import build_crewai_agents

def build_tasks(brand_name: str, use_web_search: bool):
    perception_agent, reasoning_agent, planning_agent, action_agent = build_crewai_agents(
        brand_name, use_web_search
    )

    t1 = Task(
        description=(
            f"Use the 'Collect Brand Signals' tool to collect signals about {brand_name}. "
            f"Pass brand_name='{brand_name}' and use_web_search={use_web_search}. "
            "Return ONLY the JSON output from the tool."
        ),
        agent=perception_agent,
        expected_output="JSON list of signals",
    )

    t2 = Task(
        description=(
            "Use the 'Extract Insights from Signals' tool. "
            "Pass the signals JSON from the previous task as the signals_json parameter. "
            "Return ONLY the JSON output from the tool."
        ),
        agent=reasoning_agent,
        context=[t1],
        expected_output="JSON list of insights",
    )

    t3 = Task(
        description=(
            "Use the 'Create Strategic Plans' tool. "
            "Pass the insights JSON from the previous task as the insights_json parameter. "
            "Return ONLY the JSON output from the tool."
        ),
        agent=planning_agent,
        context=[t2],
        expected_output="JSON list of plans",
    )

    t4 = Task(
        description=(
            "Use the 'Generate Actions from Plans' tool. "
            "Pass the plans JSON from the previous task as the plans_json parameter. "
            "Return ONLY the JSON output from the tool."
        ),
        agent=action_agent,
        context=[t3],
        expected_output="JSON list of actions",
    )

    return [t1, t2, t3, t4]

