"""Run model"""
from sqlalchemy import Column, String, Text, Integer, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


def generate_uuid():
    return str(uuid.uuid4())


class Run(Base):
    """Run model - experiment execution history"""

    __tablename__ = "runs"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    experiment_id = Column(String(36), ForeignKey("experiments.id", ondelete="CASCADE"), nullable=False, index=True)
    question = Column(Text, nullable=False)
    generated_sql = Column(Text)
    execution_result_json = Column(JSON)
    status = Column(String(50), nullable=False, index=True)
    latency_ms = Column(Integer)
    token_count = Column(Integer)
    error_message = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    experiment = relationship("Experiment", back_populates="runs")

    def __repr__(self):
        return f"<Run(id={self.id}, experiment_id={self.experiment_id}, status={self.status})>"
