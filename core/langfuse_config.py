"""
Langfuse integration for LLM observability.
Tracks all LLM calls, agent execution, CrewAI runs, and metadata.
"""

import os
from functools import wraps
from typing import Callable, Optional, Dict, Any

from langfuse import Langfuse
from langfuse.decorators import observe, langfuse_context


# =====================================================
# Langfuse Initialization
# =====================================================

def init_langfuse():
    """Initialize Langfuse client from environment variables."""
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")
    host = os.getenv("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")

    if not public_key or not secret_key:
        print("⚠️ Langfuse not configured (missing keys)")
        return None

    try:
        client = Langfuse(
            public_key=public_key,
            secret_key=secret_key,
            host=host,
        )
        print("✅ Langfuse observability enabled")
        return client
    except Exception as e:
        print(f"⚠️ Langfuse init failed: {e}")
        return None


# Global Langfuse client
langfuse_client = init_langfuse()


# =====================================================
# LLM Generation Tracking (Manual)
# =====================================================

def track_llm_generation(
    name: str,
    model: str,
    input_text: str,
    output_text: str,
    metadata: Optional[Dict[str, Any]] = None,
):
    """
    Track a single LLM generation manually.
    """
    if not langfuse_client:
        return

    try:
        langfuse_client.generation(
            name=name,
            model=model,
            input=input_text,
            output=output_text,
            metadata=metadata or {},
        )
    except Exception as e:
        print(f"⚠️ Langfuse generation tracking error: {e}")


# =====================================================
# Agent Execution Span Tracking
# =====================================================

def track_agent_span(agent_name: str):
    """
    Decorator to track agent execution as a Langfuse span.

    Usage:
        @track_agent_span("PerceptionAgent")
        def process(self):
            ...
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not langfuse_client:
                return func(*args, **kwargs)

            span = langfuse_client.span(
                name=agent_name,
                metadata={"function": func.__name__},
            )

            try:
                result = func(*args, **kwargs)
                
                # Safe output handling
                try:
                    output_str = str(result)[:1000] if result is not None else "No output"
                except Exception:
                    output_str = "Output conversion failed"
                
                span.end(output=output_str)
                return result
            except Exception as e:
                span.end(level="ERROR", status_message=str(e))
                raise

        return wrapper
    return decorator


# =====================================================
# CrewAI Execution Tracking (FIXED – BUG #3)
# =====================================================

@observe()
def track_crewai_execution(
    brand_name: str,
    use_web_search: bool,
    results: dict,
    metadata: Optional[Dict[str, Any]] = None,
):
    """
    Track entire CrewAI execution.
    Call this AFTER crew.kickoff() completes.
    """
    if not langfuse_client:
        return

    metadata = metadata or {}
    
    # Safe results handling
    try:
        signals_count = len(results.get("signals", [])) if results else 0
        insights_count = len(results.get("insights", [])) if results else 0
        plans_count = len(results.get("plans", [])) if results else 0
        actions_count = len(results.get("actions", [])) if results else 0
    except Exception:
        signals_count = insights_count = plans_count = actions_count = 0

    langfuse_context.update_current_trace(
        name="brand_analysis",
        user_id=brand_name,
        metadata={
            "brand": brand_name,
            "use_web_search": use_web_search,
            "signals_count": signals_count,
            "insights_count": insights_count,
            "plans_count": plans_count,
            "actions_count": actions_count,
            **metadata,
        },
        tags=["crewai", "brand_guardian"],
    )
    
    