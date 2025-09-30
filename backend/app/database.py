"""Database configuration and session management.

This module sets up a SQLAlchemy engine and session factory.  It reads
connection details from environment variables.  Alembic can use the
`DATABASE_URL` environment variable to perform migrations.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://user:password@db:5432/genspark")

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """Yield a database session.

    Each request gets its own session which is closed when the request
    finishes.  Use this dependency in FastAPI route handlers.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()