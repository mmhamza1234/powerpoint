"""Base class for all agents in the multi‑agent system."""

from __future__ import annotations

from abc import ABC, abstractmethod
from sqlalchemy.orm import Session

class BaseAgent(ABC):
    """Abstract base class for all agents."""

    def __init__(self, db: Session, presentation, manager: 'ProjectManagerAgent' | None = None):
        self.db = db
        self.presentation = presentation
        self.manager = manager

    @abstractmethod
    def run(self) -> None:
        """Execute the core logic of the agent."""
        raise NotImplementedError