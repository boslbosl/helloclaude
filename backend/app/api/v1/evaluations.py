"""Evaluation API endpoints"""
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.evaluation import Evaluation
from app.models.experiment import Experiment
from app.models.testset import Testset
from app.schemas.evaluation import EvaluationCreate, EvaluationResponse
from app.services.evaluation_service import EvaluationService

router = APIRouter()


@router.post("/", response_model=EvaluationResponse, status_code=201)
def create_evaluation(
    evaluation: EvaluationCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Create and run evaluation"""
    # Check if experiment and testset exist
    experiment = db.query(Experiment).filter(Experiment.id == evaluation.experiment_id).first()
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")

    testset = db.query(Testset).filter(Testset.id == evaluation.testset_id).first()
    if not testset:
        raise HTTPException(status_code=404, detail="Testset not found")

    # Create evaluation record
    db_evaluation = Evaluation(
        experiment_id=evaluation.experiment_id,
        testset_id=evaluation.testset_id,
        status="pending"
    )
    db.add(db_evaluation)
    db.commit()
    db.refresh(db_evaluation)

    # Run evaluation in background
    def run_eval():
        eval_service = EvaluationService(db)
        eval_service.run_evaluation(db_evaluation.id)

    background_tasks.add_task(run_eval)

    return db_evaluation


@router.get("/", response_model=List[EvaluationResponse])
def list_evaluations(
    experiment_id: str = None,
    testset_id: str = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List evaluations"""
    query = db.query(Evaluation)
    if experiment_id:
        query = query.filter(Evaluation.experiment_id == experiment_id)
    if testset_id:
        query = query.filter(Evaluation.testset_id == testset_id)
    evaluations = query.offset(skip).limit(limit).all()
    return evaluations


@router.get("/{evaluation_id}", response_model=EvaluationResponse)
def get_evaluation(evaluation_id: str, db: Session = Depends(get_db)):
    """Get evaluation by ID"""
    evaluation = db.query(Evaluation).filter(Evaluation.id == evaluation_id).first()
    if not evaluation:
        raise HTTPException(status_code=404, detail="Evaluation not found")
    return evaluation


@router.get("/{evaluation_id}/results")
def get_evaluation_results(evaluation_id: str, db: Session = Depends(get_db)):
    """Get evaluation results"""
    evaluation = db.query(Evaluation).filter(Evaluation.id == evaluation_id).first()
    if not evaluation:
        raise HTTPException(status_code=404, detail="Evaluation not found")

    return {
        "evaluation_id": evaluation.id,
        "status": evaluation.status,
        "metrics": evaluation.metrics_json,
        "results": [
            {
                "testcase_id": r.testcase_id,
                "passed": r.passed,
                "sql_match": r.sql_match,
                "result_match": r.result_match,
                "error_type": r.error_type,
                "error_message": r.error_message
            }
            for r in evaluation.results
        ]
    }
