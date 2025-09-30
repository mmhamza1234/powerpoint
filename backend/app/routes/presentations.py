"""API routes for managing presentation jobs."""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from uuid import UUID

from ..database import get_db
from ..models.presentations import Presentation, AgentLog
from ..schemas.presentations import (
    PresentationCreate,
    PresentationResponse,
)
from ..services.jobs import create_presentation_job, enqueue_presentation_job

router = APIRouter(prefix="/api/presentations", tags=["presentations"])


@router.post("/create", response_model=PresentationResponse)
def create_presentation(
    payload: PresentationCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    """Create a new presentation job and start processing it in the background."""
    presentation = create_presentation_job(db, payload)
    # Kick off background processing via Celery
    enqueue_presentation_job.delay(str(presentation.id))
    return presentation


@router.get("/{presentation_id}/status", response_model=PresentationResponse)
def get_presentation_status(presentation_id: UUID, db: Session = Depends(get_db)):
    presentation = db.query(Presentation).filter(Presentation.id == presentation_id).first()
    if not presentation:
        raise HTTPException(status_code=404, detail="Presentation not found")
    return presentation


@router.get("/{presentation_id}/download")
def download_presentation_file(presentation_id: UUID, db: Session = Depends(get_db)):
    presentation = db.query(Presentation).filter(Presentation.id == presentation_id).first()
    if not presentation or not presentation.file_path:
        raise HTTPException(status_code=404, detail="File not ready or not found")
    from fastapi.responses import FileResponse

    return FileResponse(presentation.file_path, filename=f"{presentation.id}.pptx")


@router.post("/batch", response_model=list[PresentationResponse])
def create_batch_jobs(
    payloads: list[PresentationCreate],
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    presentations = []
    for payload in payloads:
        presentation = create_presentation_job(db, payload)
        enqueue_presentation_job.delay(str(presentation.id))
        presentations.append(presentation)
    return presentations