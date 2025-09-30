"""Agent responsible for error handling and recovery."""

from __future__ import annotations

import logging
import time

from .base import BaseAgent

logger = logging.getLogger(__name__)


class ErrorHandlingAgent(BaseAgent):
    """Implements retry logic and escalation for failed tasks."""

    def handle_error(self, agent: BaseAgent, error: Exception) -> None:
        logger.error("Error in agent %s: %s", agent.__class__.__name__, error)
        # Example exponential backoff retry (simplified)
        max_retries = 3
        delay = 2
        for attempt in range(max_retries):
            try:
                time.sleep(delay * attempt)
                logger.info("Retrying %s, attempt %d", agent.__class__.__name__, attempt + 1)
                agent.run()
                return
            except Exception as exc:
                logger.warning("Retry %d failed for %s: %s", attempt + 1, agent.__class__.__name__, exc)
                continue
        # Escalate error after retries exhausted
        logger.critical("Agent %s failed after retries; escalation required", agent.__class__.__name__)