# API Usage Guide

## Start the Project

```bash
docker compose up --build
```

## Health Check

```bash
curl http://localhost:8000/health
```

## Upload CSV

```bash
curl -X POST "http://localhost:8000/jobs/upload" \
  -F "file=@sample_data/transactions.csv"
```

## Check Job Status

```bash
curl http://localhost:8000/jobs/1/status
```

## Get Job Results

```bash
curl http://localhost:8000/jobs/1/results
```
