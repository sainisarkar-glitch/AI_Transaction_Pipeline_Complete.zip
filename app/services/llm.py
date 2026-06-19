def generate_transaction_summary(total_records: int, valid_records: int, suspicious_records: int, risk_reasons: list[str]) -> str:
    """Fallback AI-style summary. Replace with Gemini/OpenAI API call if needed."""
    suspicious_rate = round((suspicious_records / total_records) * 100, 2) if total_records else 0
    reasons = ", ".join(sorted(set(risk_reasons))) if risk_reasons else "No major risk reasons detected"

    return (
        f"Processed {total_records} transactions. "
        f"After cleaning and validation, {valid_records} records were stored successfully. "
        f"The pipeline flagged {suspicious_records} suspicious transactions "
        f"with an estimated suspicious rate of {suspicious_rate}%. "
        f"Primary risk signals: {reasons}."
    )
