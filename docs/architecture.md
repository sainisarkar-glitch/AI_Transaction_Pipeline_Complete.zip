# Architecture

```text
User / Client
    |
    v
FastAPI Backend
    |
    |-- Stores job metadata --> PostgreSQL
    |
    |-- Sends background task --> Redis Queue
                                  |
                                  v
                              Celery Worker
                                  |
                                  |-- Reads CSV with Pandas
                                  |-- Cleans and validates transactions
                                  |-- Detects suspicious transactions
                                  |-- Generates AI-style summary
                                  v
                              PostgreSQL Results
```

## Flow

1. User uploads a CSV file through `/jobs/upload`.
2. FastAPI creates a job record in PostgreSQL.
3. FastAPI sends the processing task to Redis.
4. Celery worker picks the task and processes the CSV asynchronously.
5. Results, suspicious records, and summaries are stored in PostgreSQL.
6. User checks status and results through REST APIs.
