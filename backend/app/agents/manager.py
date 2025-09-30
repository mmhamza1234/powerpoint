"""Orchestration agent that coordinates the workflow of all other agents."""

from __future__ import annotations

import logging
from typing import List

from sqlalchemy.orm import Session

from ..models.presentations import Presentation
from ..services.jobs import log_agent_action
from .base import BaseAgent
from .scraping_agent import WebScrapingAgent
from .design_agent import DesignPreservationAgent
from .generation_agent import PowerPointGenerationAgent
from .validation_agent import ContentValidationAgent
from .qa_agent import QualityAssuranceAgent
from .error_agent import ErrorHandlingAgent


logger = logging.getLogger(__name__)


class ProjectManagerAgent(BaseAgent):
    """Coordinates the entire multi‑agent workflow."""

    def __init__(self, db: Session, presentation: Presentation):
        super().__init__(db=db, presentation=presentation, manager=None)
        # Manager will register itself as the manager on subagents
        self.subagents: List[BaseAgent] = []

    def run_workflow(self) -> None:
        """Execute the workflow by delegating tasks to subagents."""
        # Instantiate agents with dependency injection
        scraping_agent = WebScrapingAgent(self.db, self.presentation, manager=self)
        design_agent = DesignPreservationAgent(self.db, self.presentation, manager=self)
        generation_agent = PowerPointGenerationAgent(self.db, self.presentation, manager=self)
        validation_agent = ContentValidationAgent(self.db, self.presentation, manager=self)
        qa_agent = QualityAssuranceAgent(self.db, self.presentation, manager=self)
        error_agent = ErrorHandlingAgent(self.db, self.presentation, manager=self)
        self.subagents = [scraping_agent, design_agent, generation_agent, validation_agent, qa_agent]

        # Run agents sequentially with simple error handling.  In production
        # you could run some agents in parallel or add retries.
        for agent in self.subagents:
            try:
                log_agent_action(
                    self.db,
                    presentation_id=self.presentation.id,
                    agent_name=agent.__class__.__name__,
                    action="start",
                    status="running",
                )
                agent.run()
                log_agent_action(
                    self.db,
                    presentation_id=self.presentation.id,
                    agent_name=agent.__class__.__name__,
                    action="finish",
                    status="success",
                )
            except Exception as exc:
                # Let the error agent handle the failure
                log_agent_action(
                    self.db,
                    presentation_id=self.presentation.id,
                    agent_name=agent.__class__.__name__,
                    action="error",
                    status="failed",
                    details={"error": str(exc)},
                )
                error_agent.handle_error(agent=agent, error=exc)
                # After handling, break or continue depending on severity
                break