"""Check the local Mode 1 Python environment without opening a serial device."""

from __future__ import annotations

import importlib.metadata
import platform
import sys
from pathlib import Path

REQUIRED_DISTRIBUTIONS = ("numpy", "scipy", "matplotlib", "pyserial")


def requirements_path_from_project_root() -> str:
    """Return a portable requirements path for the source or release layout."""
    script = Path(__file__).resolve()
    for root in script.parents:
        if not (root / "README.md").is_file():
            continue
        for candidate in (
            root / "software_emg" / "mode1" / "requirements-mode1.txt",
            root / "scripts de python" / "requirements-mode1.txt",
        ):
            if candidate.is_file():
                return candidate.relative_to(root).as_posix()
    return "requirements-mode1.txt"


def main() -> int:
    """Report missing direct packages and list adapters without opening one."""
    versions: dict[str, str] = {}
    missing: list[str] = []
    for distribution in REQUIRED_DISTRIBUTIONS:
        try:
            versions[distribution] = importlib.metadata.version(distribution)
        except importlib.metadata.PackageNotFoundError:
            missing.append(distribution)

    if missing:
        requirements = requirements_path_from_project_root()
        print("Mode 1 preflight: required Python packages are missing: " + ", ".join(missing), file=sys.stderr)
        print("From the repository root, install them with:", file=sys.stderr)
        print(f'  python -m pip install -r "{requirements}"', file=sys.stderr)
        return 2

    print(f"Python {platform.python_version()} ({platform.system()} {platform.machine()})")
    for distribution, version in versions.items():
        print(f"{distribution} {version}")

    try:
        from serial.tools import list_ports

        ports = list(list_ports.comports())
    except Exception as exc:  # pragma: no cover - operating-system adapter enumeration
        print(f"Serial-port enumeration failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 3

    if not ports:
        print("No serial ports detected. No serial session was opened.")
    else:
        print(f"Detected {len(ports)} serial port(s); no port was opened.")
        for port in ports:
            print(f"{port.device}: {port.description}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
