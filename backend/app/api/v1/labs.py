"""Lab API endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.lab import Lab
from app.schemas.lab import LabCreate, LabUpdate, LabResponse

router = APIRouter()


@router.post("/", response_model=LabResponse, status_code=201)
def create_lab(lab: LabCreate, db: Session = Depends(get_db)):
    """Create a new lab"""
    # Check if lab with same name exists
    existing = db.query(Lab).filter(Lab.name == lab.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Lab with this name already exists")

    db_lab = Lab(**lab.model_dump())
    db.add(db_lab)
    db.commit()
    db.refresh(db_lab)
    return db_lab


@router.get("/", response_model=List[LabResponse])
def list_labs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all labs"""
    labs = db.query(Lab).offset(skip).limit(limit).all()
    return labs


@router.get("/{lab_id}", response_model=LabResponse)
def get_lab(lab_id: str, db: Session = Depends(get_db)):
    """Get lab by ID"""
    lab = db.query(Lab).filter(Lab.id == lab_id).first()
    if not lab:
        raise HTTPException(status_code=404, detail="Lab not found")
    return lab


@router.put("/{lab_id}", response_model=LabResponse)
def update_lab(lab_id: str, lab_update: LabUpdate, db: Session = Depends(get_db)):
    """Update lab"""
    lab = db.query(Lab).filter(Lab.id == lab_id).first()
    if not lab:
        raise HTTPException(status_code=404, detail="Lab not found")

    for key, value in lab_update.model_dump(exclude_unset=True).items():
        setattr(lab, key, value)

    db.commit()
    db.refresh(lab)
    return lab


@router.delete("/{lab_id}", status_code=204)
def delete_lab(lab_id: str, db: Session = Depends(get_db)):
    """Delete lab"""
    lab = db.query(Lab).filter(Lab.id == lab_id).first()
    if not lab:
        raise HTTPException(status_code=404, detail="Lab not found")

    db.delete(lab)
    db.commit()
    return None
