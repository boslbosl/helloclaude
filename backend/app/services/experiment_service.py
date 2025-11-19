"""Experiment service for running experiments"""
import time
import random
import sqlparse
from typing import List, Dict, Any
from sqlalchemy.orm import Session

from app.models.experiment import Experiment
from app.models.fewshot import FewShot
from app.models.dataset import Dataset
from app.services.llm.base import LLMProvider
from app.services.llm.openai_provider import OpenAIProvider


class ExperimentService:
    """Service for running LLM experiments"""

    def __init__(self, db: Session):
        self.db = db
        self.llm_provider: LLMProvider = OpenAIProvider()

    def build_prompt(self, experiment: Experiment, question: str) -> str:
        """
        Build prompt from experiment config and question

        Args:
            experiment: Experiment model
            question: User question

        Returns:
            Formatted prompt string
        """
        config = experiment.config_json
        prompt_template = config.get('prompt_template', '')

        # Get few-shot examples
        fewshots = self._select_fewshots(experiment)
        fewshot_text = self._format_fewshots(fewshots)

        # Get dataset schema
        schema_text = self._get_schema(experiment.project_id)

        # Format prompt
        prompt = prompt_template.format(
            schema=schema_text,
            examples=fewshot_text,
            question=question
        )

        return prompt

    def _select_fewshots(self, experiment: Experiment) -> List[FewShot]:
        """Select few-shot examples based on strategy"""
        config = experiment.config_json
        strategy = config.get('fewshot_strategy', 'random')
        count = config.get('fewshot_count', 3)
        fewshot_ids = config.get('fewshot_ids', [])

        if strategy == 'manual' and fewshot_ids:
            # Use manually specified few-shots
            fewshots = self.db.query(FewShot).filter(FewShot.id.in_(fewshot_ids)).all()
        elif strategy == 'random':
            # Random selection
            all_fewshots = self.db.query(FewShot).filter(
                FewShot.project_id == experiment.project_id
            ).all()
            fewshots = random.sample(all_fewshots, min(count, len(all_fewshots)))
        else:
            # Default: random
            all_fewshots = self.db.query(FewShot).filter(
                FewShot.project_id == experiment.project_id
            ).all()
            fewshots = random.sample(all_fewshots, min(count, len(all_fewshots)))

        return fewshots

    def _format_fewshots(self, fewshots: List[FewShot]) -> str:
        """Format few-shot examples for prompt"""
        if not fewshots:
            return ""

        formatted = []
        for i, fs in enumerate(fewshots, 1):
            formatted.append(f"Example {i}:")
            formatted.append(f"Question: {fs.question}")
            formatted.append(f"SQL: {fs.sql}")
            formatted.append("")

        return "\n".join(formatted)

    def _get_schema(self, project_id: str) -> str:
        """Get dataset schema for project"""
        datasets = self.db.query(Dataset).filter(Dataset.project_id == project_id).all()

        if not datasets:
            return "No datasets available."

        schema_parts = []
        for ds in datasets:
            schema_parts.append(f"Table: {ds.name}")
            if ds.schema_json and 'columns' in ds.schema_json:
                for col in ds.schema_json['columns']:
                    schema_parts.append(f"  - {col['name']} ({col['type']})")
            schema_parts.append("")

        return "\n".join(schema_parts)

    def generate_sql(self, experiment: Experiment, question: str) -> Dict[str, Any]:
        """
        Generate SQL from question

        Args:
            experiment: Experiment model
            question: User question

        Returns:
            Dictionary with generated_sql, latency_ms, token_count, error
        """
        start_time = time.time()

        try:
            # Build prompt
            prompt = self.build_prompt(experiment, question)

            # Generate SQL using LLM
            response = self.llm_provider.generate(prompt, experiment.config_json)

            # Extract SQL from response
            generated_sql = self._extract_sql(response.text)

            latency_ms = int((time.time() - start_time) * 1000)

            return {
                'generated_sql': generated_sql,
                'latency_ms': latency_ms,
                'token_count': response.token_count,
                'error': None
            }

        except Exception as e:
            latency_ms = int((time.time() - start_time) * 1000)
            return {
                'generated_sql': None,
                'latency_ms': latency_ms,
                'token_count': 0,
                'error': str(e)
            }

    def _extract_sql(self, text: str) -> str:
        """Extract SQL from LLM response"""
        # Remove markdown code blocks
        text = text.strip()
        if '```sql' in text.lower():
            start = text.lower().find('```sql') + 6
            end = text.find('```', start)
            if end != -1:
                text = text[start:end]
        elif '```' in text:
            start = text.find('```') + 3
            end = text.find('```', start)
            if end != -1:
                text = text[start:end]

        # Format SQL
        text = text.strip()
        text = sqlparse.format(text, reindent=True, keyword_case='upper')

        return text

    def execute_sql(self, sql: str, project_id: str) -> Dict[str, Any]:
        """
        Execute SQL query (mock implementation for now)

        Args:
            sql: SQL query
            project_id: Project ID

        Returns:
            Dictionary with columns, rows, row_count, error
        """
        # TODO: Implement actual SQL execution against dataset
        # For now, return mock result
        return {
            'columns': ['id', 'name', 'value'],
            'rows': [
                [1, 'Alice', 100],
                [2, 'Bob', 200]
            ],
            'row_count': 2,
            'error': None
        }
