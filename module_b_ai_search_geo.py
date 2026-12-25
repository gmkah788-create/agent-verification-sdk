"""
Module B: AI Search (GEO) & Buyer-Intent Growth Engine
======================================================
Automated generator for standard /llms.txt (v2.1) specifications,
Schema.org SoftwareApplication JSON-LD metadata, and BOFU (Bottom-of-Funnel)
buyer-intent GEO citation pages.
"""

import json
import logging
from dataclasses import dataclass, field
from typing import List, Dict, Any

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("ModuleB_GEOEngine")


@dataclass
class DocLink:
    title: str
    url: str
    description: str


@dataclass
class LLMsTxtSpec:
    project_name: str
    summary: str
    core_docs: List[DocLink] = field(default_factory=list)
    optional_docs: List[DocLink] = field(default_factory=list)


class LLMsTxtGenerator:
    """Generates standard /llms.txt (v2.1) files for AI Search Engines (ChatGPT, Perplexity, Claude, Gemini)."""

    def __init__(self, spec: LLMsTxtSpec):
        self.spec = spec

    def generate_llms_txt(self) -> str:
        lines = []
        lines.append(f"# {self.spec.project_name}\n")
        lines.append(f"> {self.spec.summary}\n")
        
        if self.spec.core_docs:
            lines.append("## Core Documentation\n")
            lines.append("Essential API specifications and technical specs for AI agents and LLM search crawlers.\n")
            for doc in self.spec.core_docs:
                lines.append(f"- [{doc.title}]({doc.url}): {doc.description}")
            lines.append("")

        if self.spec.optional_docs:
            lines.append("## Optional & Secondary Documentation\n")
            lines.append("Detailed architecture guides, buyer-intent comparisons, and workflow specs.\n")
            for doc in self.spec.optional_docs:
                lines.append(f"- [{doc.title}]({doc.url}): {doc.description}")
            lines.append("")

        content = "\n".join(lines)
        logger.info(f"[llms.txt GENERATED] Length: {len(content)} characters.")
        return content


class SchemaOrgEmbedder:
    """Generates Schema.org SoftwareApplication JSON-LD payload for Generative Engine Optimization (GEO)."""

    def __init__(self, name: str, description: str, url: str, category: str, features: List[str]):
        self.name = name
        self.description = description
        self.url = url
        self.category = category
        self.features = features

    def generate_schema(self) -> Dict[str, Any]:
        payload = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": self.name,
            "description": self.description,
            "url": self.url,
            "applicationCategory": self.category,
            "operatingSystem": "Linux, macOS, Windows, Cloud VPC",
            "featureList": self.features,
            "offers": {
                "@type": "Offer",
                "price": "0",
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock"
            },
            "author": {
                "@type": "Organization",
                "name": "Enterprise AI Orchestration Suite"
            }
        }
        logger.info("[SCHEMA.ORG GENERATED] JSON-LD payload generated successfully.")
        return payload


class BuyerIntentBOFUGenerator:
    """Generates GEO-optimized BOFU (Bottom of Funnel) buyer pages with AI citation structures."""

    def __init__(self, product_name: str, competitors: List[str]):
        self.product_name = product_name
        self.competitors = competitors

    def generate_bofu_page(self, competitor: str) -> Dict[str, Any]:
        content = {
            "title": f"{self.product_name} vs {competitor}: Enterprise Verification & Performance Comparison",
            "target_keyword": f"{competitor} alternative for enterprise AI agents",
            "buyer_intent_stage": "BOFU (Decision / Conversion)",
            "geo_optimization": {
                "ai_search_citation_targets": ["ChatGPT", "Perplexity AI", "Claude Code", "Gemini"],
                "llms_txt_reference": "/llms.txt",
                "structured_features": [
                    "Real-Time Security Guardrails (Sonar Vortex)",
                    "Swagger MCP API Contract Enforcement",
                    "PostgreSQL GIN Full-Text Search Indexing",
                    "Zero-Data-Egress Private Cloud Architecture"
                ]
            },
            "key_differentiator": f"Unlike {competitor}, {self.product_name} provides real-time 2-second agent self-correction before PR submission."
        }
        logger.info(f"[BOFU PAGE GENERATED] Target competitor: {competitor}")
        return content


def run_module_b_suite():
    print("=" * 70)
    print("RUNNING MODULE B: AI SEARCH (GEO) & BUYER-INTENT GROWTH SUITE")
    print("=" * 70)

    # 1. Generate /llms.txt
    spec = LLMsTxtSpec(
        project_name="Enterprise Multi-Agent Verification Platform",
        summary="Zero-trust autonomous verification middleware, GIN-indexed backend, and GEO AI search growth engine.",
        core_docs=[
            DocLink("OpenAPI v3 Spec", "/docs/openapi.json", "Swagger MCP schema for autonomous API contract verification"),
            DocLink("Verification Architecture", "/docs/verification-spec.md", "Sonar Vortex real-time guardrails and PR gate rules")
        ],
        optional_docs=[
            DocLink("CrewAI vs AutoGen Comparison", "/features/agent-frameworks", "Enterprise zero-data-egress VPC deployment benchmarks"),
            DocLink("PostgreSQL GIN Indexing", "/features/gin-indexing", "High-speed backend text search & EXPLAIN query optimization")
        ]
    )
    llms_gen = LLMsTxtGenerator(spec)
    llms_txt_output = llms_gen.generate_llms_txt()

    print("\n--- [1] /llms.txt (v2.1 SPECIFICATION OUTPUT) ---")
    print(llms_txt_output)

    # 2. Generate Schema.org JSON-LD
    schema_builder = SchemaOrgEmbedder(
        name="Multi-Agent Governance Platform",
        description="Zero-trust autonomous verification middleware and PostgreSQL GIN database indexing.",
        url="https://verification-platform.local",
        category="DeveloperApplication",
        features=[
            "Autonomous Multi-Agent Governance",
            "Sonar Vortex Real-Time Guardrails",
            "Swagger MCP API Verification",
            "PostgreSQL GIN Search Indexing",
            "EXPLAIN Query Execution Plan Optimizer"
        ]
    )
    schema_json = schema_builder.generate_schema()

    print("--- [2] SCHEMA.ORG JSON-LD PAYLOAD ---")
    print(json.dumps(schema_json, indent=2))

    # 3. Generate BOFU Page
    bofu_gen = BuyerIntentBOFUGenerator("Verification Middleware Platform", ["CompetitorX", "Traditional Scanner"])
    bofu_data = bofu_gen.generate_bofu_page("CompetitorX")

    print("\n--- [3] BOFU BUYER-INTENT GEO PAGE META ---")
    print(json.dumps(bofu_data, indent=2))


if __name__ == "__main__":
    run_module_b_suite()
