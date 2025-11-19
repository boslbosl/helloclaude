"""Experiment schemas"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any


class ExperimentConfig(BaseModel):
    """Experiment configuration schema"""
    prompt_template: str
    fewshot_strategy: str = "random"  # random, similarity, manual
    fewshot_count: int = 3
    fewshot_ids: Optional[list[str]] = None
    llm_provider: str = "openai"
    llm_model: str = "gpt-4"
    temperature: float = 0.0
    max_tokens: int = 500


class ExperimentBase(BaseModel):
    """Base Experiment schema"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    config: ExperimentConfig


class ExperimentCreate(ExperimentBase):
    """Experiment creation schema"""
    project_id: str


class ExperimentUpdate(BaseModel):
    """Experiment update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    config: Optional[ExperimentConfig] = None


class ExperimentResponse(BaseModel):
    """Experiment response schema"""
    id: str
    project_id: str
    name: str
    description: Optional[str] = None
    config: Dict[str, Any]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
