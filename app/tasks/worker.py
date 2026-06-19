from app.db.session import SessionLocal
from app.services.processor import process_transaction_file
from app.tasks.celery_app import celery_app


@celery_app.task(name="process_transactions")
def process_transactions(job_id: int, file_path: str):
    db = SessionLocal()
    try:
        process_transaction_file(job_id=job_id, file_path=file_path, db=db)
    finally:
        db.close()
