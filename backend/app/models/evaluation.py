"""Evaluation and EvaluationResult models"""
from sqlalchemy import Column, String, Text, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


def generate_uuid():
    return str(uuid.uuid4())


class Evaluation(Base):
    """Evaluation model - testset-based evaluation"""

    __tablename__ = "evaluations"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    experiment_id = Column(String(36), ForeignKey("experiments.id", ondelete="CASCADE"), nullable=False, index=True)
    testset_id = Column(String(36), ForeignKey("testsets.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(String(50), nullable=False, default="pending", index=True)
    metrics_json = Column(JSON)
    started_at = Column(DateTime(timezone=True))
    completed_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    experiment = relationship("Experiment", back_populates="evaluations")
    testset = relationship("Testset")
    results = relationship("EvaluationResult", back_populates="evaluation", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Evaluation(id={self.id}, experiment_id={self.experiment_id}, status={self.status})>"


class EvaluationResult(Base):
    """EvaluationResult model - individual test case evaluation result"""

    __tablename__ = "evaluation_results"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    evaluation_id = Column(String(36), ForeignKey("evaluations.id", ondelete="CASCADE"), nullable=False, index=True)
    testcase_id = Column(String(36), ForeignKey("testcases.id", ondelete="CASCADE"), nullable=False, index=True)
    run_id = Column(String(36), ForeignKey("runs.id", ondelete="SET NULL"))
    passed = Column(Boolean, nullable=False, index=True)
    sql_match = Column(Boolean)
    result_match = Column(Boolean)
    error_type = Column(String(100), index=True)
    error_message = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    evaluation = relationship("Evaluation", back_populates="results")
    testcase = relationship("TestCase")
    run = relationship("Run")

    def __repr__(self):
        return f"<EvaluationResult(id={self.id}, evaluation_id={self.evaluation_id}, passed={self.passed})>"
