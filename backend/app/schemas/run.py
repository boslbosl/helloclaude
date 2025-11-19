"""Run schemas"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any


class RunCreate(BaseModel):
    """Run creation schema"""
    question: str = Field(..., min_length=1)


class RunResponse(BaseModel):
    """Run response schema"""
    id: str
    experiment_id: str
    question: str
    generated_sql: Optional[str] = None
    execution_result_json: Optional[Dict[str, Any]] = None
    status: str
    latency_ms: Optional[int] = None
    token_count: Optional[int] = None
    error_message: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
