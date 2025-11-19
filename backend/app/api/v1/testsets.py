"""Testset API endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.testset import Testset, TestCase
from app.models.project import Project
from app.schemas.testset import TestsetCreate, TestsetUpdate, TestsetResponse, TestCaseCreate

router = APIRouter()


@router.post("/", response_model=TestsetResponse, status_code=201)
def create_testset(testset: TestsetCreate, db: Session = Depends(get_db)):
    """Create a new testset"""
    # Check if project exists
    project = db.query(Project).filter(Project.id == testset.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Create testset
    testset_dict = testset.model_dump(exclude={'testcases'})
    db_testset = Testset(**testset_dict)
    db.add(db_testset)
    db.flush()

    # Add testcases
    if testset.testcases:
        for tc in testset.testcases:
            db_testcase = TestCase(testset_id=db_testset.id, **tc.model_dump())
            db.add(db_testcase)

    db.commit()
    db.refresh(db_testset)
    return db_testset


@router.get("/", response_model=List[TestsetResponse])
def list_testsets(project_id: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List testsets"""
    query = db.query(Testset)
    if project_id:
        query = query.filter(Testset.project_id == project_id)
    testsets = query.offset(skip).limit(limit).all()
    return testsets


@router.get("/{testset_id}", response_model=TestsetResponse)
def get_testset(testset_id: str, db: Session = Depends(get_db)):
    """Get testset by ID"""
    testset = db.query(Testset).filter(Testset.id == testset_id).first()
    if not testset:
        raise HTTPException(status_code=404, detail="Testset not found")
    return testset


@router.put("/{testset_id}", response_model=TestsetResponse)
def update_testset(testset_id: str, testset_update: TestsetUpdate, db: Session = Depends(get_db)):
    """Update testset"""
    testset = db.query(Testset).filter(Testset.id == testset_id).first()
    if not testset:
        raise HTTPException(status_code=404, detail="Testset not found")

    for key, value in testset_update.model_dump(exclude_unset=True).items():
        setattr(testset, key, value)

    db.commit()
    db.refresh(testset)
    return testset


@router.post("/{testset_id}/testcases", status_code=201)
def add_testcase(testset_id: str, testcase: TestCaseCreate, db: Session = Depends(get_db)):
    """Add testcase to testset"""
    testset = db.query(Testset).filter(Testset.id == testset_id).first()
    if not testset:
        raise HTTPException(status_code=404, detail="Testset not found")

    db_testcase = TestCase(testset_id=testset_id, **testcase.model_dump())
    db.add(db_testcase)
    db.commit()
    db.refresh(db_testcase)
    return db_testcase


@router.delete("/{testset_id}", status_code=204)
def delete_testset(testset_id: str, db: Session = Depends(get_db)):
    """Delete testset"""
    testset = db.query(Testset).filter(Testset.id == testset_id).first()
    if not testset:
        raise HTTPException(status_code=404, detail="Testset not found")

    db.delete(testset)
    db.commit()
    return None
