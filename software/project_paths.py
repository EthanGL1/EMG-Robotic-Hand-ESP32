"""Shared repository data locations for source and analysis tools."""

from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = REPOSITORY_ROOT / "data" / "raw_csv"
PROCESSED_RESULTS_DIR = REPOSITORY_ROOT / "data" / "processed_results"
