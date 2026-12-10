#!/usr/bin/env python3
"""Regenera el manifiesto público y SHA256SUMS de forma determinista."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import os
import subprocess
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "documentacion" / "MANIFIESTO_DE_PUBLICACION.csv"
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
        "diseno_3d/MANIFEST.csv",
        "diseno_3d/mano_derecha/documentacion/Consumo_PLA_por_grupo.csv",
        "diseno_3d/mano_derecha/documentacion/Inventario_STL.csv",
        "electronica/materiales_y_costos/BOM.csv",
    }
)
EXISTING_HUMAN_EMG_CSVS = {
    "datos/datos_originales/emg_20261124_095357.csv": "Registro monocanal original; reposo y gesto anular.",
    "datos/datos_originales/emg_20261124_095444.csv": "Registro monocanal original; reposo, gestos de dedos y puño.",
    "datos/datos_originales/emg_20261124_134402.csv": "Registro monocanal original; reposo, gestos de dedos y puño.",
    "datos/datos_originales/emg_20261124_163514.csv": "Registro monocanal original; reposo, gestos de dedos y puño.",
    "datos/datos_originales/emg_dual_20261124_174114.csv": "Registro original de dos canales; gestos y fases experimentales.",
}
BALANCED_SAMPLE_FILES = {
    f"datos/muestras_equilibradas/muestras/M{sample:02d}_R{(sample - 1) // 4 + 1:02d}.csv": (
        f"Submuestra equilibrada M{sample:02d}; 98.000 filas; grupo de grabación "
        f"R{(sample - 1) // 4 + 1:02d}; identidad de participante no confirmada."
    )
    for sample in range(1, 25)
}
BALANCED_DATA_MANIFESTS = frozenset(
    {
        "datos/muestras_equilibradas/manifest_ensayos.csv",
        "datos/muestras_equilibradas/manifest_muestras.csv",
        "datos/muestras_equilibradas/registros_origen.csv",
    }
)
PUBLIC_HUMAN_EMG_CSVS = {**EXISTING_HUMAN_EMG_CSVS, **BALANCED_SAMPLE_FILES}
DATA_DISTRIBUTION_RIGHTS = (
    "El propietario confirma que cuenta con autorización para distribución pública; "
    "no se asigna licencia general de reutilización ni se afirma aprobación ética"
)
PUBLIC_MEDIA_FILES = frozenset(
    {
        "diseno_3d/mano_derecha/documentacion/Inventario_visual_STL.png",
        "electronica/kicad/control_multigesto/esquematico_de_la_mano.png",
        "documentacion/figuras/cortes_transversales_stl.png",
    }
)
PUBLIC_PDF_FILES = frozenset({"electronica/kicad/control_multigesto/esquematico_de_la_mano.pdf"})
PUBLIC_PDF_PATHS = frozenset(path.casefold() for path in PUBLIC_PDF_FILES)
PUBLIC_STATIC_DOCUMENTATION_PATHS = frozenset(
    {
        "datos/resultados/README.md",
        "datos/datos_originales/README.md",
        "datos/muestras_equilibradas/README.md",
        *PUBLIC_HUMAN_EMG_CSVS,
    }
)
BLOCKED_DIRECTORY_NAMES = frozenset(
    {
        ".git",
        ".venv",
        ".venv-modo_1",
        ".venv-analisis",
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
        "datos_originales",
        "resultados",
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
    if relative.startswith("diseno_3d/mano_derecha/") and relative.lower().endswith(".stl"):
        return (
            "THIRD_PARTY_CAD_MESH",
            "CC BY-NC 3.0 scoped to attributed InMoov-derived meshes",
            "PUBLIC_PACKAGE",
            "See diseno_3d/README.md; local changes and physical-fit limits are disclosed",
        )
    if relative in {"datos/datos_originales/README.md", "datos/muestras_equilibradas/README.md"}:
        return (
            "PROJECT_DATA_USAGE_DOCUMENTATION",
            "El propietario confirma autorización para distribución pública; no se asigna licencia general de reutilización ni se afirma aprobación ética",
            "PUBLIC_PACKAGE",
            "Describe registros y submuestras sEMG; consultar procedencia y límites de identificación de participantes",
        )
    if relative in BALANCED_DATA_MANIFESTS:
        return (
            "PROJECT_DATA_INVENTORY",
            "Metadatos de muestras y segmentos; no constituye una licencia de uso de los datos",
            "PUBLIC_PACKAGE",
            "Manifiesto del paquete equilibrado de 24 submuestras; identidades de participantes no confirmadas",
        )
    if relative in PUBLIC_HUMAN_EMG_CSVS:
        return (
            "HUMAN_ORIGIN_DATA_RIGHTS_OWNER_CONFIRMED",
            DATA_DISTRIBUTION_RIGHTS,
            "PUBLIC_PACKAGE_OWNER_CONFIRMED",
            PUBLIC_HUMAN_EMG_CSVS[relative],
        )
    if relative.startswith(("firmware/", "software/")):
        return (
            "PROJECT_SOFTWARE_SOURCE",
            "No blanket reuse license stated; see documentacion/LICENCIAS_Y_ATRIBUCIONES.md",
            "PUBLIC_PACKAGE",
            "Project source; do not infer a license from repository visibility",
        )
    if relative.startswith("electronica/kicad/"):
        return (
            "PROJECT_EDITABLE_SCHEMATIC_SOURCE",
            "No blanket reuse license stated; see documentacion/LICENCIAS_Y_ATRIBUCIONES.md",
            "PUBLIC_PACKAGE",
            "Editable KiCad source; physical wiring unverified",
        )
    if relative.startswith(("documentacion/", "diseno_3d/", "electronica/", "datos/", "herramientas/")) or relative in {
        "README.md",
        "CHANGELOG.md",
    }:
        return (
            "PROJECT_DOCUMENTATION_OR_DATA_INVENTORY",
            "No blanket reuse license stated; see documentacion/LICENCIAS_Y_ATRIBUCIONES.md",
            "PUBLIC_PACKAGE",
            "Engineering documentation or inventory",
        )
    return (
        "PROJECT_CONFIGURATION",
        "No blanket reuse license stated; see documentacion/LICENCIAS_Y_ATRIBUCIONES.md",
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
        allowed_csvs = PUBLIC_INVENTORY_CSVS | frozenset(PUBLIC_HUMAN_EMG_CSVS) | BALANCED_DATA_MANIFESTS
        return normalized.casefold() in {path.casefold() for path in allowed_csvs}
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
            # Una eliminación preparada puede seguir apareciendo en el índice hasta confirmar el commit.
            continue
        if not path.is_file() or not resolved.is_relative_to(root) or resolved in excluded:
            continue
        if not is_public_release_path(path.relative_to(ROOT).as_posix()):
            continue
        files.append(path)
    return sorted(files, key=lambda path: path.relative_to(ROOT).as_posix().casefold())


def render_manifest(files: list[Path]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(MANIFEST_COLUMNS)
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        classification, rights, destination, notes = classify(relative)
        writer.writerow((relative, path.stat().st_size, digest(path), classification, rights, destination, notes))
    return stream.getvalue().encode("utf-8")


def render_checksums(files: list[Path], manifest_bytes: bytes) -> bytes:
    entries = [
        (path.relative_to(ROOT).as_posix(), digest(path))
        for path in files
        if path.is_file() and path.resolve() != CHECKSUMS.resolve()
    ]
    entries.append((MANIFEST.relative_to(ROOT).as_posix(), hashlib.sha256(manifest_bytes).hexdigest()))
    entries.sort(key=lambda item: item[0].casefold())
    return "".join(f"{sha256}  {relative}\n" for relative, sha256 in entries).encode("utf-8")


def write_manifest(files: list[Path]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_bytes(render_manifest(files))


def write_checksums(files: list[Path]) -> None:
    CHECKSUMS.write_bytes(render_checksums(files, render_manifest(files)))


def check_generated_files(files: list[Path]) -> list[str]:
    expected = {
        MANIFEST: render_manifest(files),
    }
    expected[CHECKSUMS] = render_checksums(files, expected[MANIFEST])
    return [
        f"{path.relative_to(ROOT).as_posix()} is missing or out of date"
        for path, content in expected.items()
        if not path.is_file() or path.read_bytes() != content
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or verify the public release manifest and SHA-256 list.")
    parser.add_argument("--check", action="store_true", help="verify generated files without changing them")
    args = parser.parse_args(argv)
    files = content_files()
    if args.check:
        problems = check_generated_files(files)
        if problems:
            for problem in problems:
                print(problem)
            print("Run `python herramientas/build_release_manifests.py` after staging authorized files.")
            return 1
        print(f"Release manifest and SHA256SUMS are current ({len(files)} content files).")
        return 0
    write_manifest(files)
    write_checksums(files)
    print(f"Indexed {len(files)} content files; SHA256SUMS covers {len(files) + 1} files including the manifest.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
