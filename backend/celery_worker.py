"""Celery worker bootstrap script.

Run this module with `celery -A celery_worker.celery_app worker --loglevel=info`.
"""

from app.tasks import celery_app

__all__ = ("celery_app",)