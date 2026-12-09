# Scripts legacy de Windows

Estos programas corresponden a las variantes de adquisición y análisis de la fuente Windows. `OWO_legacy.py`, `grabar_emg_v2.py` y `grabar_abrir_cerrar.py` leen el protocolo de líneas del firmware legacy; no sustituyen al parser D3/V3 de `software/mode1/OWO.py`.

Usa Python 3.12 de 64 bits e instala `software/requirements.txt`. Desde la raíz del repositorio:

```powershell
python software\legacy_windows\OWO_legacy.py
python software\legacy_windows\grabar_emg_v2.py
python software\legacy_windows\grabar_abrir_cerrar.py
python software\legacy_windows\modelo_emg_torch.py data\raw_csv\emg_dual_20261124_174114.csv
```

Algunos programas abren el puerto serie al ejecutarse y muestran ventanas gráficas. Cierra Arduino Serial Monitor y otros clientes del mismo puerto. Los archivos de salida dependen del script; guarda los productos de análisis en `data/processed_results/`. La ejecución de estos scripts no se validó en esta entrega.
