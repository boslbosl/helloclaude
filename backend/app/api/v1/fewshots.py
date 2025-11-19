"""FewShot API endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.fewshot import FewShot
from app.models.project import Project
from app.schemas.fewshot import FewShotCreate, FewShotUpdate, FewShotResponse

router = APIRouter()


@router.post("/", response_model=FewShotResponse, status_code=201)
def create_fewshot(fewshot: FewShotCreate, db: Session = Depends(get_db)):
    """Create a new fewshot"""
    # Check if project exists
    project = db.query(Project).filter(Project.id == fewshot.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Convert tags list to comma-separated string
    fewshot_dict = fewshot.model_dump()
    if fewshot_dict.get('tags'):
        fewshot_dict['tags'] = ','.join(fewshot_dict['tags'])
    else:
        fewshot_dict['tags'] = ''

    db_fewshot = FewShot(**fewshot_dict)
    db.add(db_fewshot)
    db.commit()
    db.refresh(db_fewshot)
    return db_fewshot


@router.get("/", response_model=List[FewShotResponse])
def list_fewshots(project_id: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List fewshots"""
    query = db.query(FewShot)
    if project_id:
        query = query.filter(FewShot.project_id == project_id)
    fewshots = query.offset(skip).limit(limit).all()
    return fewshots


@router.get("/{fewshot_id}", response_model=FewShotResponse)
def get_fewshot(fewshot_id: str, db: Session = Depends(get_db)):
    """Get fewshot by ID"""
    fewshot = db.query(FewShot).filter(FewShot.id == fewshot_id).first()
    if not fewshot:
        raise HTTPException(status_code=404, detail="FewShot not found")
    return fewshot


@router.put("/{fewshot_id}", response_model=FewShotResponse)
def update_fewshot(fewshot_id: str, fewshot_update: FewShotUpdate, db: Session = Depends(get_db)):
    """Update fewshot"""
    fewshot = db.query(FewShot).filter(FewShot.id == fewshot_id).first()
    if not fewshot:
        raise HTTPException(status_code=404, detail="FewShot not found")

    update_dict = fewshot_update.model_dump(exclude_unset=True)
    if 'tags' in update_dict and update_dict['tags']:
        update_dict['tags'] = ','.join(update_dict['tags'])

    for key, value in update_dict.items():
        setattr(fewshot, key, value)

    db.commit()
    db.refresh(fewshot)
    return fewshot


@router.delete("/{fewshot_id}", status_code=204)
def delete_fewshot(fewshot_id: str, db: Session = Depends(get_db)):
    """Delete fewshot"""
    fewshot = db.query(FewShot).filter(FewShot.id == fewshot_id).first()
    if not fewshot:
        raise HTTPException(status_code=404, detail="FewShot not found")

    db.delete(fewshot)
    db.commit()
    return None
