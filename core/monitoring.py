"""
Monitoring and error tracking setup.
"""

import os
import logging
from pythonjsonlogger import jsonlogger

def setup_logging():
    """Configure structured logging for production."""
    
    # Create logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # JSON formatter for structured logs
    formatter = jsonlogger.JsonFormatter(
        '%(asctime)s %(name)s %(levelname)s %(message)s'
    )
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (optional)
    if os.getenv('LOG_FILE'):
        file_handler = logging.FileHandler(os.getenv('LOG_FILE'))
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def setup_sentry():
    """Initialize Sentry for error tracking (optional)."""
    sentry_dsn = os.getenv('SENTRY_DSN')
    
    if not sentry_dsn:
        print("ℹ️  Sentry not configured (set SENTRY_DSN to enable)")
        return
    
    try:
        import sentry_sdk
        from sentry_sdk.integrations.flask import FlaskIntegration
        
        sentry_sdk.init(
            dsn=sentry_dsn,
            integrations=[FlaskIntegration()],
            traces_sample_rate=0.1,  # 10% of transactions
            environment=os.getenv('FLASK_ENV', 'production')
        )
        
        print("✓ Sentry error tracking enabled")
    except ImportError:
        print("⚠️  sentry-sdk not installed")


def track_analysis_metrics(brand_name: str, duration: float, success: bool, cost: float):
    """
    Track analysis metrics (extend with your preferred monitoring tool).
    
    Args:
        brand_name: Brand being analyzed
        duration: Time taken in seconds
        success: Whether analysis succeeded
        cost: Estimated cost in USD
    """
    logger = logging.getLogger(__name__)
    
    logger.info(
        "analysis_completed",
        extra={
            "brand_name": brand_name,
            "duration_seconds": duration,
            "success": success,
            "cost_usd": cost,
            "event_type": "analysis"
        }
    )


def track_api_call(provider: str, tokens: int, cost: float):
    """Track LLM API calls for cost monitoring."""
    logger = logging.getLogger(__name__)
    
    logger.info(
        "api_call",
        extra={
            "provider": provider,
            "tokens": tokens,
            "cost_usd": cost,
            "event_type": "api_call"
        }
    )