"""
Module C: High-Speed Backend Indexing & Query Layer Framework
================================================================
Includes:
1. PostgreSQL GIN Full-Text Search Engine (DDL generation, tsvector/tsquery parsing, rank scoring)
2. Automated EXPLAIN Query Execution Plan Analyzer (Sequential Scan detection, cost analysis)
3. ORM N+1 Query Optimizer (Detection & automated select_related / prefetch_related recommendations)
"""

import json
import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("ModuleC_BackendOptimizer")

# ---------------------------------------------------------------------------
# 1. PostgreSQL GIN Full-Text Search Engine
# ---------------------------------------------------------------------------

@dataclass
class GINQueryResult:
    table_name: str
    search_query: str
    ddl_statement: str
    formatted_sql_query: str

class PostgreSQLGINSearchEngine:
    def __init__(self, table_name: str = "document_repository", content_column: str = "search_content", config_lang: str = "english"):
        self.table_name = table_name
        self.content_column = content_column
        self.config_lang = config_lang

    def generate_gin_index_ddl(self, index_name: Optional[str] = None) -> str:
        idx_name = index_name or f"idx_gin_{self.table_name}_{self.content_column}"
        ddl = (
            f"CREATE INDEX IF NOT EXISTS {idx_name} \n"
            f"ON {self.table_name} \n"
            f"USING GIN (to_tsvector('{self.config_lang}', {self.content_column}));"
        )
        return ddl

    def build_gin_search_query(self, search_terms: List[str], limit: int = 50) -> GINQueryResult:
        # Construct tsquery using prefix matching and AND operators
        formatted_terms = [f"{term.strip()}:*" for term in search_terms if term.strip()]
        tsquery_str = " & ".join(formatted_terms)
        
        sql = (
            f"SELECT id, title, {self.content_column}, \n"
            f"       ts_rank(to_tsvector('{self.config_lang}', {self.content_column}), "
            f"to_tsquery('{self.config_lang}', '{tsquery_str}')) AS rank_score\n"
            f"FROM {self.table_name}\n"
            f"WHERE to_tsvector('{self.config_lang}', {self.content_column}) @@ "
            f"to_tsquery('{self.config_lang}', '{tsquery_str}')\n"
            f"ORDER BY rank_score DESC\n"
            f"LIMIT {limit};"
        )
        
        ddl = self.generate_gin_index_ddl()
        logger.info(f"[GIN INDEX] Built GIN query for table '{self.table_name}' with {len(search_terms)} terms.")
        return GINQueryResult(
            table_name=self.table_name,
            search_query=tsquery_str,
            ddl_statement=ddl,
            formatted_sql_query=sql
        )

# ---------------------------------------------------------------------------
# 2. EXPLAIN Plan & N+1 Query Optimizer
# ---------------------------------------------------------------------------

@dataclass
class EXPLAINAnalysisReport:
    is_optimized: bool
    total_cost: float
    execution_time_ms: float
    detected_issues: List[Dict[str, Any]]
    recommendations: List[str]

@dataclass
class NPlusOneReport:
    n_plus_one_detected: bool
    offending_tables: List[str]
    recommendations: List[str]

class EXPLAINQueryOptimizer:
    def __init__(self, max_cost_threshold: float = 100.0):
        self.max_cost_threshold = max_cost_threshold

    def analyze_explain_plan(self, explain_json: Dict[str, Any]) -> EXPLAINAnalysisReport:
        plan = explain_json.get("Plan", {})
        total_cost = plan.get("Total Cost", 0.0)
        exec_time = explain_json.get("Execution Time", 0.0)
        
        issues = []
        recommendations = []
        
        # Traverse node tree to find Sequential Scans
        self._inspect_node(plan, issues, recommendations)
        
        if total_cost > self.max_cost_threshold:
            issues.append({
                "issue": "HIGH_TOTAL_COST",
                "cost": total_cost,
                "detail": f"Query total cost ({total_cost}) exceeds threshold ({self.max_cost_threshold})."
            })
            recommendations.append("Consider filtering on indexed columns or revising JOIN conditions.")
            
        is_optimized = len(issues) == 0
        logger.info(f"[EXPLAIN ANALYZER] Completed scan. Total Cost: {total_cost}, Issues: {len(issues)}")
        return EXPLAINAnalysisReport(
            is_optimized=is_optimized,
            total_cost=total_cost,
            execution_time_ms=exec_time,
            detected_issues=issues,
            recommendations=recommendations
        )

    def _inspect_node(self, node: Dict[str, Any], issues: List[Dict[str, Any]], recommendations: List[str]):
        node_type = node.get("Node Type", "")
        relation_name = node.get("Relation Name", "unknown_table")
        
        if node_type == "Seq Scan":
            cost = node.get("Total Cost", 0.0)
            issues.append({
                "issue": "SEQUENTIAL_SCAN_DETECTED",
                "table": relation_name,
                "cost": cost,
                "detail": f"Sequential full table scan detected on table '{relation_name}' with cost {cost}."
            })
            recommendations.append(
                f"Create B-Tree or GIN index on table '{relation_name}' for columns used in WHERE/JOIN clauses."
            )
            
        for child in node.get("Plans", []):
            self._inspect_node(child, issues, recommendations)

    def detect_n_plus_one(self, executed_queries: List[str]) -> NPlusOneReport:
        table_counts: Dict[str, int] = {}
        
        for q in executed_queries:
            # Simple heuristic pattern check for SELECT ... FROM table WHERE id = X
            parts = q.upper().split("FROM ")
            if len(parts) > 1:
                table_part = parts[1].split()[0].replace('"', '').replace("'", "")
                table_counts[table_part] = table_counts.get(table_part, 0) + 1
                
        n_plus_one_tables = [table for table, count in table_counts.items() if count >= 3]
        recs = []
        
        if n_plus_one_tables:
            for tbl in n_plus_one_tables:
                recs.append(
                    f"Detected N+1 query loop on table '{tbl}' ({table_counts[tbl]} repeated queries). "
                    f"In Django/SQL ORMs, use `select_related('{tbl}')` for ForeignKeys or `prefetch_related('{tbl}')` for ManyToMany/reverse relationships."
                )
                
        logger.info(f"[N+1 DETECTOR] Evaluated {len(executed_queries)} queries. N+1 detected on: {n_plus_one_tables}")
        return NPlusOneReport(
            n_plus_one_detected=len(n_plus_one_tables) > 0,
            offending_tables=n_plus_one_tables,
            recommendations=recs
        )

# ---------------------------------------------------------------------------
# Execute Full Suite Simulation
# ---------------------------------------------------------------------------

def run_module_c_suite():
    print("=" * 70)
    print("RUNNING MODULE C: HIGH-SPEED BACKEND INDEXING & QUERY LAYER SUITE")
    print("=" * 70)
    
    # 1. Test PostgreSQL GIN Search Engine
    gin_engine = PostgreSQLGINSearchEngine(table_name="document_repository", content_column="search_content")
    gin_res = gin_engine.build_gin_search_query(search_terms=["crewai", "agent", "verification"], limit=50)
    
    print("\n--- [1] POSTGRESQL GIN INDEX & QUERY ---")
    print("DDL Statement:\n", gin_res.ddl_statement)
    print("\nGenerated SQL Query:\n", gin_res.formatted_sql_query)
    
    # 2. Test EXPLAIN Plan Analyzer
    mock_explain_plan = {
        "Plan": {
            "Node Type": "Seq Scan",
            "Relation Name": "user_logs",
            "Startup Cost": 0.00,
            "Total Cost": 345.50,
            "Plan Rows": 12500,
            "Plan Width": 120
        },
        "Execution Time": 14.8
    }
    
    optimizer = EXPLAINQueryOptimizer(max_cost_threshold=100.0)
    explain_report = optimizer.analyze_explain_plan(mock_explain_plan)
    
    print("\n--- [2] EXPLAIN PLAN ANALYSIS REPORT ---")
    print(json.dumps(asdict(explain_report), indent=2))
    
    # 3. Test N+1 Query Detector
    mock_query_log = [
        "SELECT * FROM user_account WHERE id = 10",
        "SELECT * FROM user_profile WHERE user_id = 1",
        "SELECT * FROM user_profile WHERE user_id = 2",
        "SELECT * FROM user_profile WHERE user_id = 3",
        "SELECT * FROM user_profile WHERE user_id = 4",
        "SELECT * FROM user_profile WHERE user_id = 5"
    ]
    
    n_plus_one_report = optimizer.detect_n_plus_one(mock_query_log)
    print("\n--- [3] N+1 QUERY OPTIMIZATION REPORT ---")
    print(json.dumps(asdict(n_plus_one_report), indent=2))

if __name__ == "__main__":
    run_module_c_suite()
