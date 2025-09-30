# GenSpark Presentation Crawler and PowerPoint Generator

This repository contains a full‑stack, production‑grade application designed to crawl presentations hosted on GenSpark and reproduce them as high‑fidelity PowerPoint files.  The system is built around a team of AI agents that work together to extract, analyse and recreate presentation content while preserving the original design and layout.  The architecture is modular, scalable and ready to be deployed in a Docker‑based environment.

## Overview

The application comprises three major layers:

1. **Backend (Python/FastAPI)** – exposes REST APIs for creating jobs, checking status and downloading generated PowerPoint files.  It manages a PostgreSQL database for persistence, a Redis cache for task queues and uses Celery for background processing.  A multi‑agent team orchestrated via CrewAI (or similar) performs the complex scraping and file generation tasks.
2. **Frontend (React/TypeScript)** – provides a clean user interface for submitting GenSpark URLs, monitoring job progress in real time and downloading finished files.  Chakra UI is used for styling.
3. **Infrastructure** – Docker and Docker Compose files define services for the web server, Celery workers, PostgreSQL, Redis and Nginx.  Monitoring with Prometheus and Grafana is supported.

## Agent Architecture

The system relies on a hierarchical multi‑agent team.  Each agent encapsulates specialised logic:

| Agent | Responsibilities |
|------|------------------|
| **ProjectManagerAgent** | Coordinates the full workflow, breaks work into subtasks, manages retries and tracks progress in the database. |
| **WebScrapingAgent** | Uses Selenium, BeautifulSoup and requests to fetch pages from GenSpark.  Handles dynamic content and captures screenshots as needed. |
| **DesignPreservationAgent** | Extracts colour palettes, fonts, layouts and spacing metrics from downloaded slides using Pillow and OpenCV.  Produces a design specification JSON consumed by the generator. |
| **PowerPointGenerationAgent** | Builds a pixel‑perfect `.pptx` using `python-pptx`, master slides and extracted assets.  Applies the design specification. |
| **ContentValidationAgent** | Compares generated content with the original to ensure text correctness and visual similarity. |
| **QualityAssuranceAgent** | Tests the generated file across multiple PowerPoint versions and platforms; validates editability and compatibility. |
| **ErrorHandlingAgent** | Monitors task failures, implements exponential backoff and triggers human escalation when necessary. |

These agents communicate through an orchestration layer using CrewAI (or AutoGen).  Celery tasks invoke the appropriate agent classes and update the database via SQLAlchemy.  See `backend/app/agents` for code scaffolding.

## Folder Structure

```
genspark_app/
├── backend
│   ├── app
│   │   ├── agents                # Agent class definitions
│   │   ├── database.py           # SQLAlchemy session and engine setup
│   │   ├── main.py               # FastAPI entry point
│   │   ├── models                # ORM models
│   │   ├── routes                # API route handlers
│   │   ├── schemas               # Pydantic schemas
│   │   ├── services              # Business logic and background tasks
│   │   └── utils                 # Helper functions (scraping, pptx utilities, etc.)
│   ├── celery_worker.py          # Celery configuration and worker entry point
│   ├── requirements.txt          # Python dependencies
│   └── Dockerfile               # Build instructions for backend service
├── frontend                      # React application
│   ├── public
│   └── src
├── docker-compose.yml            # Orchestration of services
└── README.md                     # You are here
```

## Getting Started

1. **Clone the repo** and ensure Docker is installed on your machine.
2. **Create environment variables** (e.g. in an `.env` file) for database credentials, Redis URLs and secret keys.  See `docker-compose.yml` for expected variables.
3. **Build and run** all services with:
   ```bash
   docker compose up --build
   ```
4. **Access the API** at `http://localhost:8000/docs` for interactive documentation.
5. **Use the frontend** at `http://localhost:3000` to submit GenSpark URLs and monitor progress.

## Notes

- This repository contains a functional scaffold rather than a complete implementation.  Complex operations such as scraping GenSpark or preserving animations are stubbed out with TODO comments.  Fill in these areas according to your specific requirements.
- The multi‑agent orchestration uses simplified logic by default; integrating CrewAI requires adding your credentials and agent definitions.
- The system is designed for extensibility.  You can add new agents or swap libraries by following the existing interfaces.

## License

This project is provided as‑is without warranty.  Feel free to customise and adapt it for your own use.