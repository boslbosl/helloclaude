"""Testset schemas"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Any


class TestCaseBase(BaseModel):
    """Base TestCase schema"""
    question: str = Field(..., min_length=1)
    expected_sql: str = Field(..., min_length=1)
    expected_result_json: Optional[Any] = None


class TestCaseCreate(TestCaseBase):
    """TestCase creation schema"""
    pass


class TestCaseResponse(TestCaseBase):
    """TestCase response schema"""
    id: str
    testset_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TestsetBase(BaseModel):
    """Base Testset schema"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None


class TestsetCreate(TestsetBase):
    """Testset creation schema"""
    project_id: str
    testcases: Optional[List[TestCaseCreate]] = []


class TestsetUpdate(BaseModel):
    """Testset update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None


class TestsetResponse(TestsetBase):
    """Testset response schema"""
    id: str
    project_id: str
    version: int
    created_at: datetime
    updated_at: datetime
    testcases: List[TestCaseResponse] = []

    class Config:
        from_attributes = True
