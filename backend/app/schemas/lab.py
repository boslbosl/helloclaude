"""Lab schemas"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class LabBase(BaseModel):
    """Base Lab schema"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None


class LabCreate(LabBase):
    """Lab creation schema"""
    pass


class LabUpdate(BaseModel):
    """Lab update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None


class LabResponse(LabBase):
    """Lab response schema"""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
