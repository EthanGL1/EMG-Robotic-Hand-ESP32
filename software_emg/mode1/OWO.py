"""Punto de entrada histórico OWO para el grabador EMG V3 compartido.

La implementación única está en grabacion_emg_v3/grabador_emg_v3.py; este archivo
mantiene el comando conocido por VS Code y los accesos directos del proyecto.
"""
from pathlib import Path
import sys

_RECORDER_DIR = Path(__file__).resolve().parent / "grabacion_emg_v3"
if str(_RECORDER_DIR) not in sys.path:
    sys.path.insert(0, str(_RECORDER_DIR))

from grabador_emg_v3 import main


if __name__ == "__main__":
    raise SystemExit(main())
