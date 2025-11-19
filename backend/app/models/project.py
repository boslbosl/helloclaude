"""Project model"""
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


def generate_uuid():
    return str(uuid.uuid4())


class Project(Base):
    """Project model - independent workspace within a Lab"""

    __tablename__ = "projects"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    lab_id = Column(String(36), ForeignKey("labs.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    status = Column(String(50), nullable=False, default="active", index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    lab = relationship("Lab", back_populates="projects")
    datasets = relationship("Dataset", back_populates="project", cascade="all, delete-orphan")
    fewshots = relationship("FewShot", back_populates="project", cascade="all, delete-orphan")
    testsets = relationship("Testset", back_populates="project", cascade="all, delete-orphan")
    knowledge = relationship("Knowledge", back_populates="project", cascade="all, delete-orphan")
    experiments = relationship("Experiment", back_populates="project", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Project(id={self.id}, name={self.name}, lab_id={self.lab_id})>"
