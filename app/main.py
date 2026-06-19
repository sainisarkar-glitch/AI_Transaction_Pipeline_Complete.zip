from fastapi import FastAPI
from app.api.jobs import router as jobs_router
from app.core.config import settings
from app.db.init_db import init_db

app = FastAPI(title=settings.app_name, version="1.0.0")


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/health")
def health_check():
    return {"status": "ok", "service": settings.app_name}


@app.get("/")
def root():
    return {
        "message": "AI Transaction Processing Pipeline is running",
        "docs": "/docs",
        "health": "/health",
    }


app.include_router(jobs_router)
