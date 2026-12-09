# Restore and setup

Clone the repository and select the firmware mode matching the intended task:

```powershell
git clone https://github.com/EthanGL1/EMG-Robotic-Hand-ESP32.git
Set-Location EMG-Robotic-Hand-ESP32
git status --short --branch
```

For Mode 1, use Python 3.15 and `software/mode1/requirements-mode1.txt`. For the legacy Windows tools, use Python 3.12 x64 and `software/requirements.txt`. Keep the two Python environments separate.

Compile-only firmware instructions are in `firmware/README.md`. The version catalogue and pin assignments are in `firmware/CATALOGO_VERSIONES.md` and `docs/PINOUT.md`. Do not flash a sketch until the board variant and physical wiring have been checked.

The project checksum inventory is `SHA256SUMS.txt`; validate a file in PowerShell with `Get-FileHash -Algorithm SHA256 <path>`. The manifest generator is `tools/build_release_manifests.py`.
