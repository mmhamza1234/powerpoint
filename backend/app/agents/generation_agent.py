"""Agent that generates a PowerPoint file from scraped content and design specs."""

from __future__ import annotations

import logging
import os
import uuid

from pptx import Presentation as PptxPresentation

from .base import BaseAgent

logger = logging.getLogger(__name__)


class PowerPointGenerationAgent(BaseAgent):
    """Creates a PowerPoint presentation using python-pptx."""

    def run(self) -> None:
        logger.info("Generating PowerPoint for presentation %s", self.presentation.id)
        # Retrieve slide data and design spec from metadata
        metadata = self.presentation.metadata or {}
        raw_content = metadata.get("raw_content", {})
        design_spec = metadata.get("design_spec", {})
        # Create a new pptx
        ppt = PptxPresentation()
        ppt.slide_width = 12192000  # 13.33" in EMUs (13.33*914400)
        ppt.slide_height = 6858000  # 7.5" in EMUs
        # Generate slides (simplified)
        for slide in raw_content.get("slides", []):
            layout = ppt.slides.add_slide(ppt.slide_layouts[5])  # blank layout
            title = layout.shapes.title if layout.shapes.title else None
            if title:
                title.text = slide.get("text", "")
        # Save file to a unique path
        output_dir = os.getenv("OUTPUT_DIR", "/tmp/genspark_output")
        os.makedirs(output_dir, exist_ok=True)
        file_name = f"{self.presentation.id}.pptx"
        file_path = os.path.join(output_dir, file_name)
        ppt.save(file_path)
        self.presentation.file_path = file_path
        # Update metadata if necessary
        self.presentation.metadata = metadata
        self.db.commit()