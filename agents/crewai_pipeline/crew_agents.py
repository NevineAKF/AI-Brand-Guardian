"""
CrewAI Agent Definitions - FIXED VERSION
Defines agents using CrewAI framework with proper tool integration.
"""

from crewai import Agent, LLM
from agents.crewai_pipeline.crew_tools import (
    collect_signals_tool,
    extract_insights_tool,
    create_plans_tool,
    generate_actions_tool,
)
import os


def build_crewai_agents(brand_name: str, use_web_search: bool):
    """
    Build CrewAI agents with proper tool configuration.
    
    Args:
        brand_name: Brand to analyze
        use_web_search: Whether to use web search
        
    Returns:
        Tuple of (perception, reasoning, planning, action) agents
    """
    
    # Configure LLM for CrewAI agents
    # Option 1: Use Claude (best quality)
    if os.getenv("ANTHROPIC_API_KEY"):
        llm = LLM(
            model="anthropic/claude-sonnet-4-20250514",
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.2,
        )
    # Option 2: Use Gemini (fast and free)
    elif os.getenv("GEMINI_API_KEY"):
        llm = LLM(
            model="gemini/gemini-1.5-flash",
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.2,
        )
    # Option 3: Use OpenAI (if available)
    elif os.getenv("OPENAI_API_KEY"):
        llm = LLM(
            model="gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.2,
        )
    else:
        raise ValueError(
            "No LLM API key found! Set one of: "
            "ANTHROPIC_API_KEY, GEMINI_API_KEY, or OPENAI_API_KEY"
        )
    
    print(f"🤖 CrewAI using LLM: {llm.model}")
    
    perception = Agent(
        role="Perception Agent",
        goal=f"Collect high-quality brand signals about {brand_name}",
        backstory=(
            "You are an expert at collecting and filtering brand perception signals "
            "from multiple sources. You focus on signal quality and credibility."
        ),
        tools=[collect_signals_tool],
        llm=llm,  # ← Add LLM
        allow_delegation=False,
        verbose=True,
    )

    reasoning = Agent(
        role="Reasoning Agent",
        goal=f"Extract cognitive insights from signals about {brand_name}",
        backstory=(
            "You are an expert cognitive analyst who infers implicit beliefs, "
            "emotions, and expectations from customer feedback. You go beyond "
            "literal text to understand what customers truly think and feel."
        ),
        tools=[extract_insights_tool],
        llm=llm,  # ← Add LLM
        allow_delegation=False,
        verbose=True,
    )

    planning = Agent(
        role="Planning Agent",
        goal=f"Create strategic plans to improve {brand_name}'s perception",
        backstory=(
            "You are a brand strategist who converts insights into actionable "
            "strategic plans. You prioritize based on impact and feasibility."
        ),
        tools=[create_plans_tool],
        llm=llm,  # ← Add LLM
        allow_delegation=False,
        verbose=True,
    )

    action = Agent(
        role="Action Agent",
        goal=f"Generate concrete actions to execute plans for {brand_name}",
        backstory=(
            "You are an execution specialist who converts strategy into specific, "
            "measurable actions with clear ownership and timelines."
        ),
        tools=[generate_actions_tool],
        llm=llm,  # ← Add LLM
        allow_delegation=False,
        verbose=True,
    )

    return perception, reasoning, planning, action