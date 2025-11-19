"""Evaluation schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any


class EvaluationCreate(BaseModel):
    """Evaluation creation schema"""
    experiment_id: str
    testset_id: str


class EvaluationResultResponse(BaseModel):
    """Evaluation result response schema"""
    id: str
    evaluation_id: str
    testcase_id: str
    run_id: Optional[str] = None
    passed: bool
    sql_match: Optional[bool] = None
    result_match: Optional[bool] = None
    error_type: Optional[str] = None
    error_message: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class EvaluationResponse(BaseModel):
    """Evaluation response schema"""
    id: str
    experiment_id: str
    testset_id: str
    status: str
    metrics_json: Optional[Dict[str, Any]] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
