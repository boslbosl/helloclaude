"""Evaluation service"""
from datetime import datetime
from typing import Dict, Any
from sqlalchemy.orm import Session
import sqlparse

from app.models.evaluation import Evaluation, EvaluationResult
from app.models.testset import Testset, TestCase
from app.models.experiment import Experiment
from app.models.run import Run
from app.services.experiment_service import ExperimentService


class EvaluationService:
    """Service for evaluating experiments against testsets"""

    def __init__(self, db: Session):
        self.db = db
        self.exp_service = ExperimentService(db)

    def run_evaluation(self, evaluation_id: str) -> Dict[str, Any]:
        """
        Run evaluation

        Args:
            evaluation_id: Evaluation ID

        Returns:
            Evaluation metrics
        """
        evaluation = self.db.query(Evaluation).filter(Evaluation.id == evaluation_id).first()
        if not evaluation:
            raise ValueError("Evaluation not found")

        # Update status
        evaluation.status = "running"
        evaluation.started_at = datetime.utcnow()
        self.db.commit()

        try:
            # Get experiment and testset
            experiment = self.db.query(Experiment).filter(
                Experiment.id == evaluation.experiment_id
            ).first()
            testset = self.db.query(Testset).filter(
                Testset.id == evaluation.testset_id
            ).first()

            if not experiment or not testset:
                raise ValueError("Experiment or Testset not found")

            # Run each test case
            results = []
            for testcase in testset.testcases:
                result = self._evaluate_testcase(evaluation, experiment, testcase)
                results.append(result)

            # Calculate metrics
            metrics = self._calculate_metrics(results)

            # Update evaluation
            evaluation.status = "completed"
            evaluation.completed_at = datetime.utcnow()
            evaluation.metrics_json = metrics
            self.db.commit()

            return metrics

        except Exception as e:
            evaluation.status = "failed"
            evaluation.completed_at = datetime.utcnow()
            evaluation.metrics_json = {"error": str(e)}
            self.db.commit()
            raise

    def _evaluate_testcase(
        self,
        evaluation: Evaluation,
        experiment: Experiment,
        testcase: TestCase
    ) -> EvaluationResult:
        """Evaluate a single test case"""
        # Generate SQL
        result = self.exp_service.generate_sql(experiment, testcase.question)

        # Create run record
        db_run = Run(
            experiment_id=experiment.id,
            question=testcase.question,
            generated_sql=result.get('generated_sql'),
            execution_result_json=None,
            status="success" if result['generated_sql'] else "failed",
            latency_ms=result.get('latency_ms'),
            token_count=result.get('token_count'),
            error_message=result.get('error')
        )
        self.db.add(db_run)
        self.db.flush()

        # Compare SQL
        sql_match = False
        result_match = False
        error_type = None
        error_message = None

        if result['generated_sql']:
            sql_match = self._compare_sql(result['generated_sql'], testcase.expected_sql)
            # For now, we don't execute and compare results
            result_match = sql_match
        else:
            error_type = "generation_failed"
            error_message = result.get('error')

        passed = sql_match and not error_message

        # Create evaluation result
        eval_result = EvaluationResult(
            evaluation_id=evaluation.id,
            testcase_id=testcase.id,
            run_id=db_run.id,
            passed=passed,
            sql_match=sql_match,
            result_match=result_match,
            error_type=error_type,
            error_message=error_message
        )
        self.db.add(eval_result)

        return eval_result

    def _compare_sql(self, generated_sql: str, expected_sql: str) -> bool:
        """Compare two SQL queries (normalized)"""
        # Normalize SQL
        gen_normalized = sqlparse.format(
            generated_sql,
            reindent=True,
            keyword_case='upper',
            strip_comments=True
        ).strip()
        exp_normalized = sqlparse.format(
            expected_sql,
            reindent=True,
            keyword_case='upper',
            strip_comments=True
        ).strip()

        # Simple string comparison (could be improved with AST comparison)
        return gen_normalized == exp_normalized

    def _calculate_metrics(self, results: list[EvaluationResult]) -> Dict[str, Any]:
        """Calculate evaluation metrics"""
        total_cases = len(results)
        passed_cases = sum(1 for r in results if r.passed)
        failed_cases = sum(1 for r in results if not r.passed and not r.error_message)
        error_cases = sum(1 for r in results if r.error_message)

        sql_match_count = sum(1 for r in results if r.sql_match)
        result_match_count = sum(1 for r in results if r.result_match)

        accuracy = passed_cases / total_cases if total_cases > 0 else 0
        sql_match_rate = sql_match_count / total_cases if total_cases > 0 else 0
        result_match_rate = result_match_count / total_cases if total_cases > 0 else 0
        error_rate = error_cases / total_cases if total_cases > 0 else 0

        # Error distribution
        error_distribution = {}
        for r in results:
            if r.error_type:
                error_distribution[r.error_type] = error_distribution.get(r.error_type, 0) + 1

        return {
            "total_cases": total_cases,
            "passed_cases": passed_cases,
            "failed_cases": failed_cases,
            "error_cases": error_cases,
            "accuracy": accuracy,
            "sql_match_rate": sql_match_rate,
            "result_match_rate": result_match_rate,
            "error_rate": error_rate,
            "error_distribution": error_distribution
        }
