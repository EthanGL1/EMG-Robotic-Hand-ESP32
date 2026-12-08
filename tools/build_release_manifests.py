#!/usr/bin/env python3
"""Regenerate the public release manifest and SHA256SUMS deterministically."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path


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


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def classify(relative: str) -> tuple[str, str, str, str]:
    if relative.startswith("cad_stl/STL_derecha/") and relative.lower().endswith(".stl"):
        return (
            "THIRD_PARTY_CAD_MESH",
            "CC BY-NC 3.0 scoped to attributed InMoov-derived meshes",
            "PUBLIC_PACKAGE",
            "See cad_stl/README.md; local changes and physical-fit limits are disclosed",
        )
    if relative.startswith(("firmware/", "software_emg/")):
        return (
            "PROJECT_SOFTWARE_SOURCE",
            "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Source snapshot; do not infer a license from repository visibility",
        )
    if relative.startswith("hardware/kicad_schematic/"):
        return (
            "PROJECT_EDITABLE_SCHEMATIC_SOURCE",
            "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Editable source only; diagram exports omitted and physical wiring unverified",
        )
    if relative.startswith(("docs/", "cad_stl/", "hardware/", "experimental_data/", "tools/")) or relative in {
        "README.md",
        "CHANGELOG.md",
    }:
        return (
            "PROJECT_DOCUMENTATION_OR_DATA_INVENTORY",
            "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
            "PUBLIC_PACKAGE",
            "Documentation or non-participant inventory; no raw participant files included",
        )
    return (
        "PROJECT_CONFIGURATION",
        "No blanket reuse license stated; see docs/THIRD_PARTY_NOTICES.md",
        "PUBLIC_PACKAGE",
        "Review the referenced release documentation before reuse",
    )


def content_files() -> list[Path]:
    return sorted(
        (
            path
            for path in ROOT.rglob("*")
            if path.is_file()
            and path.resolve() != MANIFEST.resolve()
            and path.resolve() != CHECKSUMS.resolve()
        ),
        key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
    )


def write_manifest(files: list[Path]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(MANIFEST_COLUMNS)
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            classification, rights, destination, notes = classify(relative)
            writer.writerow((relative, path.stat().st_size, digest(path), classification, rights, destination, notes))


def write_checksums() -> None:
    files = sorted(
        (path for path in ROOT.rglob("*") if path.is_file() and path.resolve() != CHECKSUMS.resolve()),
        key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
    )
    CHECKSUMS.write_text(
        "".join(f"{digest(path)}  {path.relative_to(ROOT).as_posix()}\n" for path in files),
        encoding="utf-8",
        newline="",
    )


def main() -> None:
    files = content_files()
    write_manifest(files)
    write_checksums()
    print(f"Indexed {len(files)} content files; SHA256SUMS covers {len(files) + 1} files including the manifest.")


if __name__ == "__main__":
    main()
