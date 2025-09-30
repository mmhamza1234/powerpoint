"""Business logic for creating and processing presentation jobs."""

import os
import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy.orm import Session

from ..models.presentations import Presentation, AgentLog
from ..schemas.presentations import PresentationCreate

def create_presentation_job(db: Session, payload: PresentationCreate) -> Presentation:
    """Persist a new Presentation record and return it."""
    presentation = Presentation(
        source_url=payload.source_url,
        status="pending",
    )
    db.add(presentation)
    db.commit()
    db.refresh(presentation)
    return presentation


def log_agent_action(db: Session, presentation_id: uuid.UUID, agent_name: str, action: str, status: str, details: Optional[dict] = None) -> None:
    """Record an agent action to the agent_logs table."""
    log_entry = AgentLog(
        presentation_id=presentation_id,
        agent_name=agent_name,
        action=action,
        status=status,
        details=details or {},
    )
    db.add(log_entry)
    db.commit()


# Celery task entrypoint; imported here to avoid circular imports
from ..tasks import enqueue_presentation_job  # noqa: E402,F401