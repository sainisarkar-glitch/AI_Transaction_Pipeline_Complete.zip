from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String
from sqlalchemy.sql import func
from app.db.session import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, index=True, nullable=False)
    transaction_id = Column(String, index=True, nullable=True)
    customer_id = Column(String, nullable=True)
    merchant = Column(String, nullable=True)
    category = Column(String, nullable=True)
    amount = Column(Float, nullable=True)
    transaction_time = Column(String, nullable=True)
    is_suspicious = Column(Boolean, default=False)
    risk_reason = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
