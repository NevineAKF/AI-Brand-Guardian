from prometheus_client import Counter, Histogram, Gauge


class MetricsCollector:
    """
    Centralized metrics collector.
    """

    llm_requests_total = Counter(
        "llm_requests_total",
        "Total number of LLM requests",
        ["provider"]
    )

    agent_duration_seconds = Histogram(
        "agent_duration_seconds",
        "Agent execution duration",
        ["agent_name"]
    )

    cache_hit_rate = Gauge(
        "cache_hit_rate",
        "Cache hit rate"
    )

    error_count = Counter(
        "error_count_total",
        "Total number of errors"
    )

    def record_llm_call(self, provider: str):
        self.llm_requests_total.labels(provider=provider).inc()

    def record_agent_execution(self, agent_name: str, duration_seconds: float):
        self.agent_duration_seconds.labels(agent_name=agent_name).observe(
            duration_seconds
        )

    def record_error(self):
        self.error_count.inc()

