from pathlib import Path
import pandas as pd
from sqlalchemy.orm import Session

from app.models.job import Job
from app.models.transaction import Transaction
from app.models.summary import JobSummary
from app.services.llm import generate_transaction_summary

EXPECTED_COLUMNS = {
    "transaction_id": ["transaction_id", "id", "txn_id"],
    "customer_id": ["customer_id", "user_id", "client_id"],
    "merchant": ["merchant", "merchant_name", "vendor"],
    "category": ["category", "type"],
    "amount": ["amount", "transaction_amount", "value"],
    "transaction_time": ["timestamp", "transaction_time", "date", "time"],
}

HIGH_RISK_MERCHANT_KEYWORDS = ["crypto", "casino", "bet", "unknown", "gift card"]


def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]

    rename_map = {}
    for standard, candidates in EXPECTED_COLUMNS.items():
        for candidate in candidates:
            if candidate in df.columns:
                rename_map[candidate] = standard
                break

    df = df.rename(columns=rename_map)
    for standard in EXPECTED_COLUMNS:
        if standard not in df.columns:
            df[standard] = None
    return df


def _risk_check(row: pd.Series) -> tuple[bool, str]:
    reasons = []
    amount = row.get("amount")
    merchant = str(row.get("merchant") or "").lower()

    if pd.isna(amount):
        reasons.append("missing amount")
    elif amount <= 0:
        reasons.append("invalid amount")
    elif amount >= 10000:
        reasons.append("high-value transaction")

    if any(keyword in merchant for keyword in HIGH_RISK_MERCHANT_KEYWORDS):
        reasons.append("high-risk merchant keyword")

    if pd.isna(row.get("customer_id")) or str(row.get("customer_id")).strip() == "":
        reasons.append("missing customer id")

    return bool(reasons), "; ".join(reasons)


def process_transaction_file(job_id: int, file_path: str, db: Session) -> None:
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        return

    try:
        job.status = "processing"
        db.commit()

        df = pd.read_csv(Path(file_path))
        job.total_records = len(df)
        df = _normalize_columns(df)
        df = df.drop_duplicates()
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

        transactions = []
        risk_reasons = []
        suspicious_count = 0

        for _, row in df.iterrows():
            is_suspicious, reason = _risk_check(row)
            if is_suspicious:
                suspicious_count += 1
                risk_reasons.append(reason)

            transactions.append(
                Transaction(
                    job_id=job_id,
                    transaction_id=str(row.get("transaction_id")) if pd.notna(row.get("transaction_id")) else None,
                    customer_id=str(row.get("customer_id")) if pd.notna(row.get("customer_id")) else None,
                    merchant=str(row.get("merchant")) if pd.notna(row.get("merchant")) else None,
                    category=str(row.get("category")) if pd.notna(row.get("category")) else None,
                    amount=float(row.get("amount")) if pd.notna(row.get("amount")) else None,
                    transaction_time=str(row.get("transaction_time")) if pd.notna(row.get("transaction_time")) else None,
                    is_suspicious=is_suspicious,
                    risk_reason=reason,
                )
            )

        db.add_all(transactions)
        summary_text = generate_transaction_summary(
            total_records=job.total_records,
            valid_records=len(transactions),
            suspicious_records=suspicious_count,
            risk_reasons=risk_reasons,
        )
        db.add(JobSummary(job_id=job_id, summary_text=summary_text, top_risks=" | ".join(risk_reasons[:10])))

        job.valid_records = len(transactions)
        job.suspicious_records = suspicious_count
        job.status = "completed"
        db.commit()

    except Exception as exc:
        job.status = "failed"
        job.error_message = str(exc)
        db.commit()
        raise
