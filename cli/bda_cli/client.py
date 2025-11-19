"""API client for BDA Studio"""
import httpx
from typing import Dict, Any, Optional


class BDAClient:
    """Client for BDA Studio API"""

    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.client = httpx.Client(base_url=base_url)

    def create_lab(self, name: str, description: str = None) -> Dict[str, Any]:
        """Create a new lab"""
        response = self.client.post(
            "/api/v1/labs/",
            json={"name": name, "description": description}
        )
        response.raise_for_status()
        return response.json()

    def list_labs(self) -> list[Dict[str, Any]]:
        """List all labs"""
        response = self.client.get("/api/v1/labs/")
        response.raise_for_status()
        return response.json()

    def create_project(self, lab_id: str, name: str, description: str = None) -> Dict[str, Any]:
        """Create a new project"""
        response = self.client.post(
            "/api/v1/projects/",
            json={"lab_id": lab_id, "name": name, "description": description}
        )
        response.raise_for_status()
        return response.json()

    def list_projects(self, lab_id: Optional[str] = None) -> list[Dict[str, Any]]:
        """List projects"""
        params = {"lab_id": lab_id} if lab_id else {}
        response = self.client.get("/api/v1/projects/", params=params)
        response.raise_for_status()
        return response.json()

    def get_project(self, project_id: str) -> Dict[str, Any]:
        """Get project by ID"""
        response = self.client.get(f"/api/v1/projects/{project_id}")
        response.raise_for_status()
        return response.json()

    def create_fewshot(
        self,
        project_id: str,
        question: str,
        sql: str,
        description: str = None,
        tags: list[str] = None
    ) -> Dict[str, Any]:
        """Create a new fewshot"""
        response = self.client.post(
            "/api/v1/fewshots/",
            json={
                "project_id": project_id,
                "question": question,
                "sql": sql,
                "description": description,
                "tags": tags or []
            }
        )
        response.raise_for_status()
        return response.json()

    def list_fewshots(self, project_id: Optional[str] = None) -> list[Dict[str, Any]]:
        """List fewshots"""
        params = {"project_id": project_id} if project_id else {}
        response = self.client.get("/api/v1/fewshots/", params=params)
        response.raise_for_status()
        return response.json()

    def create_testset(
        self,
        project_id: str,
        name: str,
        description: str = None,
        testcases: list[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Create a new testset"""
        response = self.client.post(
            "/api/v1/testsets/",
            json={
                "project_id": project_id,
                "name": name,
                "description": description,
                "testcases": testcases or []
            }
        )
        response.raise_for_status()
        return response.json()

    def list_testsets(self, project_id: Optional[str] = None) -> list[Dict[str, Any]]:
        """List testsets"""
        params = {"project_id": project_id} if project_id else {}
        response = self.client.get("/api/v1/testsets/", params=params)
        response.raise_for_status()
        return response.json()

    def create_experiment(
        self,
        project_id: str,
        name: str,
        description: str = None,
        config: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Create a new experiment"""
        if not config:
            config = {
                "prompt_template": "Given the schema:\n{schema}\n\nExamples:\n{examples}\n\nQuestion: {question}\n\nGenerate SQL:",
                "fewshot_strategy": "random",
                "fewshot_count": 3,
                "llm_provider": "openai",
                "llm_model": "gpt-4",
                "temperature": 0.0,
                "max_tokens": 500
            }

        response = self.client.post(
            "/api/v1/experiments/",
            json={
                "project_id": project_id,
                "name": name,
                "description": description,
                "config": config
            }
        )
        response.raise_for_status()
        return response.json()

    def list_experiments(self, project_id: Optional[str] = None) -> list[Dict[str, Any]]:
        """List experiments"""
        params = {"project_id": project_id} if project_id else {}
        response = self.client.get("/api/v1/experiments/", params=params)
        response.raise_for_status()
        return response.json()

    def run_experiment(self, experiment_id: str, question: str) -> Dict[str, Any]:
        """Run experiment with a question"""
        response = self.client.post(
            f"/api/v1/runs/{experiment_id}/run",
            json={"question": question}
        )
        response.raise_for_status()
        return response.json()

    def list_runs(self, experiment_id: str) -> list[Dict[str, Any]]:
        """List runs for an experiment"""
        response = self.client.get(f"/api/v1/runs/{experiment_id}/runs")
        response.raise_for_status()
        return response.json()

    def create_evaluation(
        self,
        experiment_id: str,
        testset_id: str
    ) -> Dict[str, Any]:
        """Create and run evaluation"""
        response = self.client.post(
            "/api/v1/evaluations/",
            json={
                "experiment_id": experiment_id,
                "testset_id": testset_id
            }
        )
        response.raise_for_status()
        return response.json()

    def get_evaluation(self, evaluation_id: str) -> Dict[str, Any]:
        """Get evaluation by ID"""
        response = self.client.get(f"/api/v1/evaluations/{evaluation_id}")
        response.raise_for_status()
        return response.json()

    def get_evaluation_results(self, evaluation_id: str) -> Dict[str, Any]:
        """Get evaluation results"""
        response = self.client.get(f"/api/v1/evaluations/{evaluation_id}/results")
        response.raise_for_status()
        return response.json()
