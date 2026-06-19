# AI-Powered Transaction Processing Pipeline

A GitHub-ready backend and data engineering project for processing transaction CSV files using FastAPI, PostgreSQL, Redis, Celery, Docker, Pandas, and AI-generated insights.

## Project Highlights

- Upload transaction CSV files through REST APIs
- Process jobs asynchronously using Redis and Celery
- Clean duplicate, invalid, and missing transaction records
- Detect suspicious transactions using rule-based anomaly logic
- Generate AI-style transaction summaries with fallback logic
- Store jobs, transactions, and summaries in PostgreSQL
- Run the complete system using Docker Compose

## Tech Stack

Python, FastAPI, PostgreSQL, Redis, Celery, SQLAlchemy, Pandas, Docker, Pydantic

## Folder Structure

```text
AI_Transaction_Pipeline_GitHub_Ready/
├── app/
│   ├── api/
│   │   └── jobs.py
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   ├── init_db.py
│   │   └── session.py
│   ├── models/
│   │   ├── job.py
│   │   ├── transaction.py
│   │   └── summary.py
│   ├── schemas/
│   │   └── job.py
│   ├── services/
│   │   ├── processor.py
│   │   └── llm.py
│   ├── tasks/
│   │   ├── celery_app.py
│   │   └── worker.py
│   └── main.py
├── sample_data/
│   └── transactions.csv
├── docs/
│   ├── architecture.md
│   └── API_USAGE.md
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── env.example
└── README.md
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API status |
| POST | `/jobs/upload` | Upload transaction CSV |
| GET | `/jobs` | List all jobs |
| GET | `/jobs/{job_id}/status` | Check job status |
| GET | `/jobs/{job_id}/results` | Get processed results |

## Run Locally With Docker

```bash
docker compose up --build
```

Open API docs:

```text
http://localhost:8000/docs
```

## Upload Sample CSV

```bash
curl -X POST "http://localhost:8000/jobs/upload" \
  -F "file=@sample_data/transactions.csv"
```

## GitHub Upload Steps

```bash
git init
git add .
git commit -m "Initial commit - AI transaction processing pipeline"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/AI-Transaction-Processing-Pipeline.git
git push -u origin main
```

## Resume Bullet Points

- Developed a scalable transaction processing backend using FastAPI, PostgreSQL, Redis, Celery, and Docker.
- Built asynchronous CSV ingestion workflows for transaction validation, cleaning, anomaly detection, and results storage.
- Implemented fraud/anomaly detection logic using transaction amount, missing values, duplicate records, and merchant risk signals.
- Designed REST APIs for job upload, job tracking, result retrieval, and system health monitoring.
