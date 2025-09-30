"""Agent that performs quality assurance on the generated PowerPoint file."""

from __future__ import annotations

import logging
from pptx import Presentation as PptxPresentation

from .base import BaseAgent

logger = logging.getLogger(__name__)


class QualityAssuranceAgent(BaseAgent):
    """Ensures the generated PPTX is compatible and editable."""

    def run(self) -> None:
        logger.info("Running QA for presentation %s", self.presentation.id)
        file_path = self.presentation.file_path
        if not file_path:
            raise RuntimeError("No PPTX file to test")
        # Try to open the PPTX using python-pptx to verify integrity
        try:
            ppt = PptxPresentation(file_path)
            # Additional compatibility tests could be added here
        except Exception as exc:
            raise RuntimeError(f"Failed to open generated PPTX: {exc}")
        # If we reach here, QA passes (stub)
        logger.info("QA passed for presentation %s", self.presentation.id)