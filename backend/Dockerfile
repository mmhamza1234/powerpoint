FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libgl1 \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements first to leverage Docker cache
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app ./app

ENV PYTHONUNBUFFERED=1 \
    DATABASE_URL=postgresql+psycopg2://user:password@db:5432/genspark \
    CELERY_BROKER_URL=redis://cache:6379/0 \
    CELERY_RESULT_BACKEND=redis://cache:6379/1 \
    OUTPUT_DIR=/data/output

# Create output directory
RUN mkdir -p $OUTPUT_DIR

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]