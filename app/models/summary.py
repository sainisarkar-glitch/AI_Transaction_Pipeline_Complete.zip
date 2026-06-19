from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func
from app.db.session import Base


class JobSummary(Base):
    __tablename__ = "job_summaries"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, index=True, nullable=False)
    summary_text = Column(Text, nullable=False)
    top_risks = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
