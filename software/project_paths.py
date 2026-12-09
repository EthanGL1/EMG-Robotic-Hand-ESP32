"""Rutas compartidas para datos originales y resultados del análisis."""

from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = REPOSITORY_ROOT / "datos" / "datos_originales"
PROCESSED_RESULTS_DIR = REPOSITORY_ROOT / "datos" / "resultados"
