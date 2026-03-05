"""Centralized project paths for demo data assets.

Usage:
    from config.paths import INQUIRIES_CSV, KB_ARTICLES_JSON
"""

from __future__ import annotations

import os
from pathlib import Path


def _resolve_project_root() -> Path:
    """Resolve project root from env override or file location."""
    env_root = os.getenv("AIHACKTHON_ROOT")
    if env_root:
        return Path(env_root).expanduser().resolve()
    return Path(__file__).resolve().parent.parent


PROJECT_ROOT = _resolve_project_root()
DATA_DIR = PROJECT_ROOT / "data"
DATASETS_DIR = DATA_DIR / "datasets"
KNOWLEDGE_DIR = DATA_DIR / "knowledge"
SCENARIOS_DIR = DATA_DIR / "scenarios"

INQUIRIES_CSV = DATASETS_DIR / "inquiries.csv"
KB_ARTICLES_JSON = KNOWLEDGE_DIR / "kb_articles.json"
EDGE_CASES_CSV = SCENARIOS_DIR / "edge_cases.csv"
DEMO_FLOWS_JSON = SCENARIOS_DIR / "demo_flows.json"


def data_paths() -> dict[str, Path]:
    """Return all core data file paths in one dict."""
    return {
        "inquiries_csv": INQUIRIES_CSV,
        "kb_articles_json": KB_ARTICLES_JSON,
        "edge_cases_csv": EDGE_CASES_CSV,
        "demo_flows_json": DEMO_FLOWS_JSON,
    }

