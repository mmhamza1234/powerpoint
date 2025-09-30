"""Celery tasks for processing presentation jobs."""

import os
import json
from datetime import datetime

from celery import Celery
from sqlalchemy.orm import Session

from .database import SessionLocal
from .models.presentations import Presentation
from .services.jobs import log_agent_action
from .agents.manager import ProjectManagerAgent

CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://cache:6379/0")
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://cache:6379/1")

celery_app = Celery(
    "tasks",
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
)


@celery_app.task(name="enqueue_presentation_job")
def enqueue_presentation_job(presentation_id: str) -> None:
    """Background task that orchestrates the multi‑agent workflow."""
    db: Session = SessionLocal()
    try:
        presentation: Presentation | None = db.query(Presentation).filter(Presentation.id == presentation_id).first()
        if not presentation:
            return
        # Update status
        presentation.status = "processing"
        db.commit()
        # Instantiate the Project Manager agent and run the workflow
        manager = ProjectManagerAgent(db=db, presentation=presentation)
        try:
            manager.run_workflow()
            presentation.status = "completed"
            presentation.completed_at = datetime.utcnow()
        except Exception as exc:
            # Log error and update presentation status
            presentation.status = "failed"
            presentation.error_message = str(exc)
        finally:
            db.commit()
    finally:
        db.close()