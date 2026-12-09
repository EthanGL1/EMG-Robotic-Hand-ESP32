# Reproducibility

## Mode 1 recorder

Create a Python 3.15 environment and install the direct requirements:

```powershell
py -3.15 -m venv .venv-mode1
.\.venv-mode1\Scripts\Activate.ps1
python -m pip install -r software\mode1\requirements-mode1.txt
python software\mode1\doctor.py
python software\mode1\OWO.py --version
python software\mode1\OWO.py --help
python software\mode1\OWO.py --list-ports
```

Offline tests use synthetic frames and do not access hardware:

```powershell
python -B -m unittest discover -s software\mode1\grabacion_emg_v3\tests -p test_grabador_emg_v3.py -v
python -B -m unittest discover -s tools\tests -v
```

## Legacy analysis tools

Use Python 3.12 x64 and `software/requirements.txt`. To process the dual-channel source recording:

```powershell
python software\legacy_windows\modelo_emg_torch.py data\raw_csv\emg_dual_20261124_174114.csv
```

Record the input file, script version, filter settings, window sizes, units and evaluation split with every processed result. Store derived products under `data/processed_results/`.

## Firmware

With the Arduino toolchain listed in `ENVIRONMENT.md`, run:

```powershell
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
```

Compilation does not upload firmware. Select the exact firmware and pin map for the intended mode before wiring. Physical performance requires separate measurement with synchronized timestamps and instrumentation.

## Data

Raw CSV files and their column definitions are provided in `data/raw_csv/`. Task repetitions from the same recording are not independent participants. The data package contains no trained gesture classifier or held-out participant evaluation.
