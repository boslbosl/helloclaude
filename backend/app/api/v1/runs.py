"""Run API endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.run import Run
from app.models.experiment import Experiment
from app.schemas.run import RunCreate, RunResponse
from app.services.experiment_service import ExperimentService

router = APIRouter()


@router.post("/{experiment_id}/run", response_model=RunResponse, status_code=201)
def create_run(experiment_id: str, run_create: RunCreate, db: Session = Depends(get_db)):
    """Run experiment with a question"""
    # Check if experiment exists
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")

    # Create experiment service
    exp_service = ExperimentService(db)

    # Generate SQL
    result = exp_service.generate_sql(experiment, run_create.question)

    # Execute SQL if generation was successful
    execution_result = None
    status = "failed"
    error_message = result.get('error')

    if result['generated_sql'] and not error_message:
        try:
            execution_result = exp_service.execute_sql(
                result['generated_sql'],
                experiment.project_id
            )
            if execution_result.get('error'):
                error_message = execution_result['error']
                status = "error"
            else:
                status = "success"
        except Exception as e:
            error_message = str(e)
            status = "error"

    # Create run record
    db_run = Run(
        experiment_id=experiment_id,
        question=run_create.question,
        generated_sql=result.get('generated_sql'),
        execution_result_json=execution_result,
        status=status,
        latency_ms=result.get('latency_ms'),
        token_count=result.get('token_count'),
        error_message=error_message
    )
    db.add(db_run)
    db.commit()
    db.refresh(db_run)

    return db_run


@router.get("/{experiment_id}/runs", response_model=List[RunResponse])
def list_runs(experiment_id: str, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List runs for an experiment"""
    runs = db.query(Run).filter(Run.experiment_id == experiment_id).offset(skip).limit(limit).all()
    return runs


@router.get("/run/{run_id}", response_model=RunResponse)
def get_run(run_id: str, db: Session = Depends(get_db)):
    """Get run by ID"""
    run = db.query(Run).filter(Run.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return run
