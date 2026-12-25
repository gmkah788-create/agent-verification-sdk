import logging
import requests
from typing import Dict, Any, Optional, List

logger = logging.getLogger("VerificationSDK")
logging.basicConfig(level=logging.INFO)

class VerificationClient:
    """
    Client SDK for Autonomous AI Agent Verification Middleware and Governance Engine.
    Allows CrewAI and LangGraph agents to run 2-second real-time verification and auto-remediation.
    """
    def __init__(self, api_url: str = "http://localhost:8000", api_key: Optional[str] = None, timeout: int = 10):
        self.api_url = api_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self.headers = {"Content-Type": "application/json"}
        if self.api_key:
            self.headers["Authorization"] = f"Bearer {self.api_key}"

    def verify(self, code: str, file_path: str = "src/agent_output.py", task_id: str = "sdk_task_001") -> Dict[str, Any]:
        """
        Submits agent code for Sonar Vortex SAST scan & Swagger MCP contract validation.
        Returns verified code and PR Gate approval status.
        """
        endpoint = f"{self.api_url}/api/v1/verify-code"
        payload = {
            "task_id": task_id,
            "code_snippet": code,
            "file_path": file_path
        }
        try:
            logger.info(f"[SDK] Sending task '{task_id}' for verification...")
            res = requests.post(endpoint, json=payload, headers=self.headers, timeout=self.timeout)
            res.raise_for_status()
            return res.json()
        except Exception as e:
            logger.error(f"[SDK ERROR] Verification request failed: {e}")
            return {
                "task_id": task_id,
                "final_status": "FAILED",
                "error": str(e),
                "pr_gate_approved": False
            }

    def optimize_query(self, sql_query: str, table_name: str = "document_repository", explain_json: Optional[Dict[str, Any]] = None, executed_queries: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Submits database query for GIN Full-Text Indexing & EXPLAIN Plan Analysis.
        """
        endpoint = f"{self.api_url}/api/v1/optimize-query"
        payload = {
            "sql_query": sql_query,
            "table_name": table_name,
            "explain_json": explain_json,
            "executed_queries": executed_queries
        }
        try:
            res = requests.post(endpoint, json=payload, headers=self.headers, timeout=self.timeout)
            res.raise_for_status()
            return res.json()
        except Exception as e:
            logger.error(f"[SDK ERROR] Query optimization failed: {e}")
            return {"error": str(e)}

    def check_health(self) -> Dict[str, Any]:
        """
        Checks microservice health status.
        """
        endpoint = f"{self.api_url}/health"
        try:
            res = requests.get(endpoint, headers=self.headers, timeout=self.timeout)
            res.raise_for_status()
            return res.json()
        except Exception as e:
            return {"status": "UNHEALTHY", "error": str(e)}