import shutil
import os
import requests
import redis


class HealthCheck:
    def check_llm_connectivity(self) -> bool:
        # Placeholder: actual LLM ping later
        return True

    def check_redis_connectivity(self) -> bool:
        try:
            redis_url = os.getenv("REDIS_URL")
            if not redis_url:
                return True  # Redis optional
            r = redis.from_url(redis_url)
            r.ping()
            return True
        except Exception:
            return False

    def check_disk_space(self) -> bool:
        total, used, free = shutil.disk_usage("/")
        return free > 100 * 1024 * 1024  # 100MB

    def run_all_checks(self) -> dict:
        checks = {
            "llm": self.check_llm_connectivity(),
            "redis": self.check_redis_connectivity(),
            "disk": self.check_disk_space(),
        }

        return {
            "status": "healthy" if all(checks.values()) else "unhealthy",
            "checks": checks,
        }

