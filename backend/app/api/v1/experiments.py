"""Experiment API endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.experiment import Experiment
from app.models.project import Project
from app.schemas.experiment import ExperimentCreate, ExperimentUpdate, ExperimentResponse

router = APIRouter()


@router.post("/", response_model=ExperimentResponse, status_code=201)
def create_experiment(experiment: ExperimentCreate, db: Session = Depends(get_db)):
    """Create a new experiment"""
    # Check if project exists
    project = db.query(Project).filter(Project.id == experiment.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Check if experiment with same name exists in this project
    existing = db.query(Experiment).filter(
        Experiment.project_id == experiment.project_id,
        Experiment.name == experiment.name
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Experiment with this name already exists in this project")

    experiment_dict = experiment.model_dump()
    experiment_dict['config_json'] = experiment_dict.pop('config')

    db_experiment = Experiment(**experiment_dict)
    db.add(db_experiment)
    db.commit()
    db.refresh(db_experiment)
    return db_experiment


@router.get("/", response_model=List[ExperimentResponse])
def list_experiments(project_id: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List experiments"""
    query = db.query(Experiment)
    if project_id:
        query = query.filter(Experiment.project_id == project_id)
    experiments = query.offset(skip).limit(limit).all()
    return experiments


@router.get("/{experiment_id}", response_model=ExperimentResponse)
def get_experiment(experiment_id: str, db: Session = Depends(get_db)):
    """Get experiment by ID"""
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return experiment


@router.put("/{experiment_id}", response_model=ExperimentResponse)
def update_experiment(experiment_id: str, experiment_update: ExperimentUpdate, db: Session = Depends(get_db)):
    """Update experiment"""
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")

    update_dict = experiment_update.model_dump(exclude_unset=True)
    if 'config' in update_dict:
        update_dict['config_json'] = update_dict.pop('config')

    for key, value in update_dict.items():
        setattr(experiment, key, value)

    db.commit()
    db.refresh(experiment)
    return experiment


@router.delete("/{experiment_id}", status_code=204)
def delete_experiment(experiment_id: str, db: Session = Depends(get_db)):
    """Delete experiment"""
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")

    db.delete(experiment)
    db.commit()
    return None
