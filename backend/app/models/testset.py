"""Testset and TestCase models"""
from sqlalchemy import Column, String, Text, Integer, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


def generate_uuid():
    return str(uuid.uuid4())


class Testset(Base):
    """Testset model - collection of test cases for evaluation"""

    __tablename__ = "testsets"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    project_id = Column(String(36), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    version = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    project = relationship("Project", back_populates="testsets")
    testcases = relationship("TestCase", back_populates="testset", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Testset(id={self.id}, name={self.name}, project_id={self.project_id})>"


class TestCase(Base):
    """TestCase model - individual test case within a testset"""

    __tablename__ = "testcases"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    testset_id = Column(String(36), ForeignKey("testsets.id", ondelete="CASCADE"), nullable=False, index=True)
    question = Column(Text, nullable=False)
    expected_sql = Column(Text, nullable=False)
    expected_result_json = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    testset = relationship("Testset", back_populates="testcases")

    def __repr__(self):
        return f"<TestCase(id={self.id}, testset_id={self.testset_id})>"
