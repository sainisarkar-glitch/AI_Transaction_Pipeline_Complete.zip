from pydantic import BaseModel
from typing import Any


class JobResponse(BaseModel):
    job_id: int
    status: str
    message: str


class JobStatusResponse(BaseModel):
    job_id: int
    filename: str
    status: str
    total_records: int
    valid_records: int
    suspicious_records: int
    error_message: str | None = None


class JobResultsResponse(BaseModel):
    job_id: int
    status: str
    summary: str | None
    suspicious_transactions: list[dict[str, Any]]
