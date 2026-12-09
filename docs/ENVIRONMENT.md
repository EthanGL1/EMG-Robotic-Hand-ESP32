# Environment and dependencies

**Validation date:** 8 December 2026. Results below separate offline software tests and compilation from physical validation.

## Python recorder

The checks ran on Windows 11 x64 with Python 3.15.2, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, and pyserial 3.5. `python -m pip check` reported no broken requirements. The direct requirements for OWO Mode 1 are pinned in `software_emg/mode1/requirements-mode1.txt`; there is no full transitive lockfile.

The 61 synthetic/offline recorder tests and three manifest-generator regression tests passed. OWO 3.2.0 `--version` and `--help` returned successfully. Seven repository Python files and five Python scripts from the supplied local source bundle parsed with `ast.parse` without syntax errors; the local source programs were not executed. No COM port was enumerated or opened.

## Firmware compilation

Compile-only validation passed for all seven versioned sketches using Arduino CLI 1.6.0, ESP32 platform `esp32:esp32` 4.0.0, board target `esp32:esp32:esp32`, and ESP32Servo 6.0.0. The exact command was:

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File firmware/compile_all.ps1

Compilation did not upload or flash firmware. It does not verify the board variant, pin wiring, sampling rate, electrode safety, actuator power, or physical motion.

## KiCad and release-generation tools

`kicad-cli` was not installed in the current environment, so no ERC or schematic export was run. A prior audit recorded 31 ERC errors and 7 warnings for the baseline schematic; see `docs/KNOWN_ISSUES.md`. Those counts are historical and are not a fresh result from this reconciliation.

`tools/build_release_manifests.py` now reads a Git-index inventory and applies explicit allowlists for CSV inventories and public media. The three synthetic regression tests verify that private/staged data paths, `.git`, and untracked files are excluded. Stage only reviewed files before regenerating public manifests.

## Physical validation not performed

No serial session, firmware upload, powered servo test, EMG recording, electrode connection, electrical continuity measurement, print, mechanical assembly, or latency measurement was performed. User-reported successful operation remains a report and was not independently repeated. The exact printer, slicer, nozzle, filament, ESP32 board SKU, AD8232 breakout, servo model, supply rating, and isolation arrangement remain unverified.
