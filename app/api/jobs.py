from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.job import Job
from app.models.summary import JobSummary
from app.models.transaction import Transaction
from app.schemas.job import JobResponse, JobResultsResponse, JobStatusResponse
from app.tasks.worker import process_transactions

router = APIRouter(prefix="/jobs", tags=["Jobs"])
UPLOAD_DIR = Path("/tmp/transaction_uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload", response_model=JobResponse)
async def upload_transactions(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename or not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported")

    safe_name = f"{uuid4()}_{file.filename}"
    file_path = UPLOAD_DIR / safe_name
    content = await file.read()
    file_path.write_bytes(content)

    job = Job(filename=file.filename, status="queued")
    db.add(job)
    db.commit()
    db.refresh(job)

    process_transactions.delay(job.id, str(file_path))

    return JobResponse(job_id=job.id, status=job.status, message="File uploaded successfully. Processing started.")


@router.get("", response_model=list[JobStatusResponse])
def list_jobs(db: Session = Depends(get_db)):
    jobs = db.query(Job).order_by(Job.id.desc()).all()
    return [
        JobStatusResponse(
            job_id=job.id,
            filename=job.filename,
            status=job.status,
            total_records=job.total_records,
            valid_records=job.valid_records,
            suspicious_records=job.suspicious_records,
            error_message=job.error_message,
        )
        for job in jobs
    ]


@router.get("/{job_id}/status", response_model=JobStatusResponse)
def get_job_status(job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return JobStatusResponse(
        job_id=job.id,
        filename=job.filename,
        status=job.status,
        total_records=job.total_records,
        valid_records=job.valid_records,
        suspicious_records=job.suspicious_records,
        error_message=job.error_message,
    )


@router.get("/{job_id}/results", response_model=JobResultsResponse)
def get_job_results(job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    summary = db.query(JobSummary).filter(JobSummary.job_id == job_id).first()
    suspicious = db.query(Transaction).filter(Transaction.job_id == job_id, Transaction.is_suspicious == True).limit(50).all()

    return JobResultsResponse(
        job_id=job.id,
        status=job.status,
        summary=summary.summary_text if summary else None,
        suspicious_transactions=[
            {
                "transaction_id": item.transaction_id,
                "customer_id": item.customer_id,
                "merchant": item.merchant,
                "category": item.category,
                "amount": item.amount,
                "risk_reason": item.risk_reason,
            }
            for item in suspicious
        ],
    )
