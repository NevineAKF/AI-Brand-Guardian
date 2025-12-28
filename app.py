"""
Flask API for AI Brand Guardian
Orchestrates the AI pipeline and serves the web interface.
"""

import os
import time
import logging
from functools import wraps

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from dotenv import load_dotenv
from agents.crewai_pipeline.crew_runner import run_brand_guardian_crew
from core.cache import get_cache_manager
from core.security import SecurityValidator
from flask import Blueprint

# =========================
# Load Environment Variables
# =========================
load_dotenv()  # IMPORTANT: loads .env before using os.environ


# =========================
# Logging Setup
# =========================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("ai_brand_guardian")


# =========================
# Flask App Setup
# =========================
app = Flask(__name__, template_folder="templates")

# SECRET_KEY must exist (fail fast if missing)
if "SECRET_KEY" not in os.environ:
    raise RuntimeError("SECRET_KEY is not set in environment variables")

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]


api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")


# =========================
# CORS Configuration
# =========================
CORS(
    app,
    resources={
        r"/api/*": {
            "origins": ["http://localhost:3000"],
            "methods": ["GET", "POST"],
            "allow_headers": ["Content-Type"],
        }
    },
)


# =========================
# Rate Limiting
# =========================
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://",
)



# =========================
# Cost Controls (Config)
# =========================
DAILY_BUDGET = float(os.getenv("DAILY_BUDGET_USD", "1.0"))
MAX_ANALYSES_PER_USER = int(os.getenv("MAX_ANALYSES_PER_USER_PER_DAY", "10"))


# =========================
# Cost Tracking (In-Memory)
# =========================
class BudgetExceededError(Exception):
    pass


class CostTracker:
    """Simple in-memory cost tracker (sufficient for local / pilot use)"""

    def __init__(self):
        self.daily_cost = 0.0
        self.last_reset = time.strftime("%Y-%m-%d")

    def _reset_if_new_day(self):
        today = time.strftime("%Y-%m-%d")
        if today != self.last_reset:
            self.daily_cost = 0.0
            self.last_reset = today

    def add_cost(self, amount: float):
        self._reset_if_new_day()
        self.daily_cost += amount

        logger.info(
            f"Cost usage: ${self.daily_cost:.2f} / ${DAILY_BUDGET:.2f}"
        )

        if self.daily_cost >= DAILY_BUDGET:
            raise BudgetExceededError("Daily budget exceeded")

    def remaining(self) -> float:
        self._reset_if_new_day()
        return max(0.0, DAILY_BUDGET - self.daily_cost)


cost_tracker = CostTracker()


# =========================
# Web UI
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# Health Check
# =========================
@app.route("/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "service": "AI Brand Guardian",
            "daily_budget_remaining": round(cost_tracker.remaining(), 2),
        }
    )


# =========================
# Brand Analysis API
# =========================
@api_v1.route("/analyze", methods=["POST"])
@limiter.limit(f"{MAX_ANALYSES_PER_USER} per day")
def analyze_brand_v1():
    try:
        data = request.json or {}
        brand_name = data.get("brand_name", "").strip()
        use_web_search = bool(data.get("use_web_search", False))

        # -------- Input Validation & Sanitization --------
        try:
            brand_name = SecurityValidator.sanitize_brand_name(brand_name)
        except ValueError as e:
            logger.warning(f"Invalid brand_name input: {e}")
            return jsonify({
                "error": "Invalid brand name"
            }), 400

        # -------- Budget Check --------
        if cost_tracker.remaining() <= 0:
            return jsonify(
                {
                    "error": "Daily budget exceeded",
                    "retry_after": "24 hours",
                }
            ), 429

        logger.info(f"Starting analysis for '{brand_name}' (web_search={use_web_search})")
        # -------- Check Cache First --------
        cache = get_cache_manager()
        cached_result = cache.get(brand_name, use_web_search)

        if cached_result:
            logger.info(f"✓ Cache hit for '{brand_name}'")
            return jsonify(cached_result)

    
        # -------- Run Analysis (CrewAI ONLY) --------
        results = run_brand_guardian_crew(
            brand_name=brand_name,
            use_web_search=use_web_search,
        )


        # Rough cost estimate (safe for pilot)
        estimated_cost = 0.15 if use_web_search else 0.05
        cost_tracker.add_cost(estimated_cost)

        response = format_results_for_frontend(results, brand_name)
        
        # Cache the results
        cache.set(brand_name, use_web_search, response)

        logger.info(f"Analysis completed for '{brand_name}'")
        return jsonify(response)

    except BudgetExceededError:
        return jsonify(
            {
                "error": "Daily budget limit reached",
                "retry_after": "24 hours",
            }
        ), 429

    except Exception as e:
        logger.error("Analysis failed", exc_info=True)
        return jsonify(
            {
                "error": "Analysis failed",
                "message": "AI service temporarily unavailable. Try again later.",
            }
        ), 500


# =========================
# Results Formatter
# =========================
def format_results_for_frontend(results, brand_name):
    """Format results for frontend - handles both objects and dicts."""
    insights = results.get("insights", [])
    actions = results.get("actions", [])
    signals = results.get("signals", [])
    
    # Helper to safely get attribute from object or dict
    def safe_get(item, key, default=None):
        if isinstance(item, dict):
            return item.get(key, default)
        return getattr(item, key, default)
    
    # Filter insights by sentiment
    positive = [i for i in insights if safe_get(i, "sentiment") == "positive"]
    negative = [i for i in insights if safe_get(i, "sentiment") == "negative"]

    return {
        "brand_name": brand_name,
        "overview": {
            "total_signals": len(signals),
            "positive_percent": int(len(positive) / max(len(insights), 1) * 100),
            "negative_percent": int(len(negative) / max(len(insights), 1) * 100),
            "key_risks": len(
                [i for i in negative if safe_get(i, "confidence", 0) > 0.7]
            ),
        },
        "positive_insights": [
            {
                "title": safe_get(i, "category", "").replace("_", " ").title(),
                "description": safe_get(i, "description", ""),
                "confidence": int(safe_get(i, "confidence", 0) * 100),
            }
            for i in positive[:5]
        ],
        "negative_insights": [
            {
                "title": safe_get(i, "category", "").replace("_", " ").title(),
                "description": safe_get(i, "description", ""),
                "confidence": int(safe_get(i, "confidence", 0) * 100),
            }
            for i in negative[:5]
        ],
        "recommendations": [
            {
                "title": safe_get(a, "action_title", safe_get(a, "title", "Untitled")),
                "description": safe_get(a, "description", "No description"),
                "owner": safe_get(a, "owner", "Unassigned"),
                "timeline": safe_get(a, "timeline", "Not specified"),
                "type": safe_get(safe_get(a, "action_type"), "value", safe_get(a, "focus_area", "general")),
            }
            for a in actions[:10]
        ],
    }


# =========================
# Error Handlers
# =========================
@app.errorhandler(429)
def handle_rate_limit(e):
    return jsonify(
        {
            "error": "Rate limit exceeded",
            "message": f"Max {MAX_ANALYSES_PER_USER} analyses per day",
        }
    ), 429


@app.errorhandler(500)
def handle_internal_error(e):
    logger.error("Internal server error", exc_info=True)
    return jsonify(
        {
            "error": "Internal server error",
            "message": "Something went wrong",
        }
    ), 500

app.register_blueprint(api_v1)

# =========================
# App Runner
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    print("=" * 60)
    print("🛡️  AI BRAND GUARDIAN - LOCAL / PILOT MODE")
    print("=" * 60)
    print(f"✓ Rate limit: {MAX_ANALYSES_PER_USER} / day / IP")
    print(f"✓ Daily budget: ${DAILY_BUDGET}")
    print(f"✓ Running on port {port}")
    print("=" * 60)

    app.run(debug=False, host="0.0.0.0", port=port)
