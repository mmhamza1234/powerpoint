"""Entry point for the FastAPI application."""

import logging
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes import presentations

# Configure logging
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))


def create_app() -> FastAPI:
    app = FastAPI(title="GenSpark PPT Generator", version="1.0.0")
    # Configure CORS (allow all for simplicity)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    # Include routers
    app.include_router(presentations.router)
    return app


app = create_app()