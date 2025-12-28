import logging
import signal
from contextlib import contextmanager
from agents.interfaces.base_agent import BaseAgent

logger = logging.getLogger(__name__)


@contextmanager
def timeout_context(seconds: int):
    def timeout_handler(signum, frame):
        raise TimeoutError("Operation timed out")

    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)


class ErrorBoundary:
    """
    Isolates agent failures and prevents pipeline crashes.
    """

    def __init__(self, agent: BaseAgent, timeout: int, fallback):
        self.agent = agent
        self.timeout = timeout
        self.fallback = fallback

    def execute(self, input_data):
        try:
            with timeout_context(self.timeout):
                return self.agent.process(input_data)
        except TimeoutError:
            logger.error(f"Agent {self.agent} timed out")
            return self.fallback(input_data)
        except Exception as e:
            logger.error(f"Agent {self.agent} failed: {e}")
            return self.fallback(input_data)


