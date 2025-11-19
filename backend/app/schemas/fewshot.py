"""FewShot schemas"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class FewShotBase(BaseModel):
    """Base FewShot schema"""
    question: str = Field(..., min_length=1)
    sql: str = Field(..., min_length=1)
    description: Optional[str] = None
    tags: Optional[List[str]] = None


class FewShotCreate(FewShotBase):
    """FewShot creation schema"""
    project_id: str


class FewShotUpdate(BaseModel):
    """FewShot update schema"""
    question: Optional[str] = Field(None, min_length=1)
    sql: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
    tags: Optional[List[str]] = None


class FewShotResponse(FewShotBase):
    """FewShot response schema"""
    id: str
    project_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

    @classmethod
    def model_validate(cls, obj):
        # Convert tags string to list
        if hasattr(obj, 'tags') and isinstance(obj.tags, str):
            obj.tags = [t.strip() for t in obj.tags.split(',')] if obj.tags else []
        return super().model_validate(obj)
