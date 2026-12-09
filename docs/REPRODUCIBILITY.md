# Reproducibility and data boundary

## What can be rerun from this repository

### OWO Mode 1 software checks

The packaged application is under software_emg/mode1/. It uses runtime serial-port discovery and does not assume COM4. The recorded test environment was Windows, Python 3.15.2, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, and pyserial 3.5. Direct requirements are listed in requirements-mode1.txt; this is not a full transitive lockfile.

From the repository root:

    python --version
    python "software_emg/mode1/doctor.py"
    python "software_emg/mode1/OWO.py" --version
    python "software_emg/mode1/OWO.py" --help
    python "software_emg/mode1/OWO.py" --list-ports
    python -B -m unittest discover -s "software_emg/mode1/grabacion_emg_v3/tests" -p "test_grabador_emg_v3.py" -v
    python -B -m unittest discover -s "tools/tests" -v

The `doctor.py` preflight reports missing direct dependencies with an installation command and lists available adapters without opening a port. Its missing-package path was exercised with Python's `-S` mode. On 8 December 2026, 61 recorder tests and three release-manifest tests passed with synthetic/offline fixtures. The manifest tests verify that untracked data and blocked tracked paths do not enter the public inventory. `OWO.py --version` and `--help` passed without opening a serial port. No port enumeration, connected acquisition, board rate, analog conversion, or sensor-quality validation was performed. Windows was the only operating system tested; Linux and macOS portability remains unverified.

### Arduino firmware

The seven sketches are versioned under firmware/. All seven compiled in this reconciliation with Arduino CLI 1.6.0, ESP32 platform 4.0.0, ESP32Servo 6.0.0, and target `esp32:esp32:esp32`. See `docs/ENVIRONMENT.md` for the validation record. Compilation is not firmware upload or hardware validation.

Example compile command, if the board platform and library are already installed:

    arduino-cli compile --fqbn esp32:esp32:esp32 "firmware/mode3/v4_baseline/mano_abrir_cerrar_v4_latency"

No upload command is included. Review the version README and physical wiring before any use.

## What cannot be independently reproduced here

Human-derived raw recordings and their participant-level metadata are excluded. Therefore, this repository cannot regenerate the local row counts, exploratory D05 replay, or manuscript figures. No model weights or trained gesture classifier exist in this release. Source-level V4 timing values are not a substitute for measured device-to-motion latency.

The local project reports five historical CSVs with 1,081,463 rows and four incomplete partial captures with 6,861 rows. These figures are documentary inventory counts, not public data or performance results. One historical file is a single dual-channel session with eight repetitions per active label; those repetitions are not independent participants. The D05 exploratory replay reused the same session for calibration and evaluation and must not be presented as independent accuracy.

To reproduce physical performance, obtain authorized data, identify the exact board/sensors/servo variant, instrument signal/decision/PWM/movement with synchronized clocks, and predefine the endpoint and evaluation split. This repository does not include the permissions or validated setup required to do so.

