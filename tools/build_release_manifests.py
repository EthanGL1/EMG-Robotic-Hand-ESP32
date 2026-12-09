#!/usr/bin/env python3
"""Regenerate the public release manifest and SHA256SUMS deterministically."""

from __future__ import annotations

import csv
import hashlib
import os
import subprocess
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "PUBLIC_RELEASE_MANIFEST.csv"
CHECKSUMS = ROOT / "SHA256SUMS.txt"
MANIFEST_COLUMNS = (
    "path",
    "bytes",
    "sha256",
    "classification",
    "license_or_rights",
    "destination",
    "notes",
)
PUBLIC_INVENTORY_CSVS = frozenset(
    {
        "cad/stl/MANIFEST.csv",
        "cad/stl/STL_derecha/Documentacion/Consumo_PLA_por_grupo.csv",
        "cad/stl/STL_derecha/Documentacion/Inventario_STL.csv",
        "hardware/bom/BOM.csv",
        "data/raw_csv/emg_20261124_095357.csv",
        "data/raw_csv/emg_20261124_095444.csv",
        "data/raw_csv/emg_20261124_134402.csv",
        "data/raw_csv/emg_20261124_163514.csv",
        "data/raw_csv/emg_dual_20261124_174114.csv",
    }
)
PUBLIC_MEDIA_FILES = frozenset({"cad/stl/STL_derecha/Documentacion/Inventario_visual_STL.png"})
PUBLIC_PDF_FILES = frozenset({"hardware/kicad/current_multigesture/esquematico_de_la_mano.pdf"})
PUBLIC_PDF_PATHS = frozenset(path.casefold() for path in PUBLIC_PDF_FILES)
PUBLIC_STATIC_DOCUMENTATION_PATHS = frozenset({"data/processed_results/README.md"})
BLOCKED_DIRECTORY_NAMES = frozenset(
    {
        ".git",
        ".venv",
        ".venv-mode1",
        ".venv-research",
        ".venv-legacy",
        "venv",
        "env",
        "contexto",
        "raw",
        "recordings",
        "grabaciones",
        "__pycache__",
        ".ipynb_checkpoints",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        ".cache",
        ".tox",
        ".nox",
        "build",
        "dist",
        "node_modules",
        "site-packages",
        "processed_results",
        "results",
        "reports",
        "checkpoints",
        "test-results",
    }
)
PRIVATE_OR_GENERATED_SUFFIXES = frozenset(
    {
        ".json",
        ".jsonl",
        ".zip",
        ".pdf",
        ".pyc",
        ".pyo",
        ".tmp",
        ".temp",
        ".bak",
        ".npy",
        ".npz",
        ".mat",
        ".parquet",
        ".pkl",
        ".pickle",
        ".h5",
        ".hdf5",
        ".doc",
        ".docx",
        ".pptx",
        ".xls",
        ".xlsx",
        ".db",
        ".sqlite",
        ".sqlite3",
        ".rds",
        ".rda",
        ".sav",
        ".sas7bdat",
        ".fits",
        ".feather",
        ".erc",
        ".rpt",
        ".junit",
        ".log",
        ".onnx",
        ".pt",
        ".pth",
        ".keras",
        ".pem",
        ".key",
        ".p12",
        ".pfx",
        ".crt",
        ".bin",
        ".elf",
        ".hex",
        ".o",
        ".a",
        ".wav",
        ".mp3",
        ".mp4",
        ".mov",
        ".heic",
    }
)
SENSITIVE_FILENAME_MARKERS = (
    "participant", "consent", "recording", "partial", "checkpoint",
    "resultados_pruebas", "test_results", "test-results", "test_report",
    "execution_report", "coverage",
)


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def classify(relative: str) -> tuple[str, str, str, str]:
    if relative.startswith("cad/stl/STL_derecha/") and relative.lower().endswith(".stl"):
        return (
            "THIRD_PARTY_CAD_MESH",
            "CC BY-NC 3.0 scoped to attributed InMoov-derived meshes",
            "PUBLIC_PACKAGE",
            "See cad/stl/README.md; local changes and physical-fit limits are disclosed",
        )
    if relative.startswith("data/raw_csv/"):
        return (
            "PROJECT_RAW_SIGNAL_DATA",
            "No blanket data reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Project sEMG measurements; column definitions are documented in data/raw_csv/README.md",
        )
    if relative.startswith(("firmware/", "software/")):
        return (
            "PROJECT_SOFTWARE_SOURCE",
            "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Project source; do not infer a license from repository visibility",
        )
    if relative.startswith("hardware/kicad/"):
        return (
            "PROJECT_EDITABLE_SCHEMATIC_SOURCE",
            "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Editable KiCad source; physical wiring unverified",
        )
    if relative.startswith(("docs/", "cad/", "hardware/", "data/", "tools/")) or relative in {
        "README.md",
        "CHANGELOG.md",
    }:
        return (
            "PROJECT_DOCUMENTATION_OR_DATA_INVENTORY",
            "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Engineering documentation or inventory",
        )
    return (
        "PROJECT_CONFIGURATION",
        "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
        "PUBLIC_PACKAGE",
        "Review the referenced release documentation before reuse",
    )


def is_public_release_path(relative: str) -> bool:
    normalized = PurePosixPath(relative).as_posix()
    parts = PurePosixPath(normalized).parts
    folded_parts = {part.casefold() for part in parts}
    name = PurePosixPath(normalized).name.casefold()
    suffix = PurePosixPath(normalized).suffix.casefold()
    if (
        folded_parts & BLOCKED_DIRECTORY_NAMES
        and normalized.casefold() not in {path.casefold() for path in PUBLIC_STATIC_DOCUMENTATION_PATHS}
    ):
        return False
    if name in {"desktop.ini", "thumbs.db"} or any(marker in name for marker in SENSITIVE_FILENAME_MARKERS):
        return False
    if (
        suffix in PRIVATE_OR_GENERATED_SUFFIXES
        and normalized.casefold() not in PUBLIC_PDF_PATHS
    ):
        return False
    if suffix == ".csv":
        return normalized.casefold() in {path.casefold() for path in PUBLIC_INVENTORY_CSVS}
    if suffix in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".tif", ".tiff"}:
        return normalized.casefold() in {path.casefold() for path in PUBLIC_MEDIA_FILES}
    return True


def content_files() -> list[Path]:
    result = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "--cached", "-z"],
        check=True,
        capture_output=True,
    )
    root = ROOT.resolve()
    excluded = {MANIFEST.resolve(), CHECKSUMS.resolve()}
    files: list[Path] = []
    for entry in result.stdout.split(b"\0"):
        if not entry:
            continue
        path = ROOT / os.fsdecode(entry)
        try:
            resolved = path.resolve(strict=True)
        except FileNotFoundError:
            # A staged deletion may still appear in the index until committed.
            continue
        if not path.is_file() or not resolved.is_relative_to(root) or resolved in excluded:
            continue
        if not is_public_release_path(path.relative_to(ROOT).as_posix()):
            continue
        files.append(path)
    return sorted(files, key=lambda path: path.relative_to(ROOT).as_posix().casefold())


def write_manifest(files: list[Path]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(MANIFEST_COLUMNS)
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            classification, rights, destination, notes = classify(relative)
            writer.writerow((relative, path.stat().st_size, digest(path), classification, rights, destination, notes))


def write_checksums(files: list[Path]) -> None:
    checksum_files = [*files]
    if MANIFEST.is_file() and MANIFEST.resolve() not in {path.resolve() for path in checksum_files}:
        checksum_files.append(MANIFEST)
    checksum_files = sorted(
        (path for path in checksum_files if path.is_file() and path.resolve() != CHECKSUMS.resolve()),
        key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
    )
    CHECKSUMS.write_text(
        "".join(f"{digest(path)}  {path.relative_to(ROOT).as_posix()}\n" for path in checksum_files),
        encoding="utf-8",
        newline="",
    )


def main() -> None:
    files = content_files()
    write_manifest(files)
    write_checksums(files)
    print(f"Indexed {len(files)} content files; SHA256SUMS covers {len(files) + 1} files including the manifest.")


if __name__ == "__main__":
    main()
