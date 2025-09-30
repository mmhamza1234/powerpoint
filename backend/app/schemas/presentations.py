"""Pydantic schemas for request and response bodies."""

import uuid
from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, HttpUrl, Field


class PresentationCreate(BaseModel):
    source_url: HttpUrl = Field(..., description="GenSpark URL to be processed")


class PresentationMetadata(BaseModel):
    """Optional metadata returned when a job is completed."""
    design_spec: Optional[dict[str, Any]] = None
    validation_report: Optional[dict[str, Any]] = None


class PresentationResponse(BaseModel):
    id: uuid.UUID
    source_url: HttpUrl
    status: str
    created_at: datetime
    completed_at: Optional[datetime]
    error_message: Optional[str]
    file_path: Optional[str]
    metadata: Optional[PresentationMetadata]

    class Config:
        orm_mode = True