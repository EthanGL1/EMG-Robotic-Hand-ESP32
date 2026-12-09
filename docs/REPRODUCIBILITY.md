# Reproducibilidad

Los comandos de ejemplo se ejecutan desde la raíz del repositorio. Mantén entornos Python separados para la adquisición del Modo 1 y el análisis offline; usa las versiones y dependencias indicadas en `software/requirements/`.

## Entorno de adquisición

```powershell
py -3.15 -m venv .venv-mode1
.\.venv-mode1\Scripts\python.exe -m pip install -r software\requirements\mode1.txt
.\.venv-mode1\Scripts\python.exe software\mode1\doctor.py
.\.venv-mode1\Scripts\python.exe software\mode1\OWO.py --list-ports
```

La enumeración no abre un puerto. Selecciona el puerto del ESP32 al ejecutar la captura y cierra el monitor serial antes de abrirlo desde OWO.

## Análisis offline

```powershell
py -3.12 -m venv .venv-research
.\.venv-research\Scripts\python.exe -m pip install -r software\requirements\research-analysis.txt
.\.venv-research\Scripts\python.exe software\machine_learning\modelo_emg_torch.py RUTA_LOCAL_A_CSV_AUTORIZADO
```

Proporciona un archivo con uno de los esquemas admitidos en [datos y modelos](DATA_AND_MODELS.md). Los CSV humanos no se incluyen en el repositorio. No uses registros sin autorización de análisis.

## Firmware y archivos reproducibles

El catálogo de firmware y `SHA256SUMS.txt` permiten identificar las fuentes activas. `cad/stl/MANIFEST.csv` identifica las mallas distribuidas; la carpeta contiene una selección parcial, sin perfil de laminado universal ni G-code.

Los scripts funcionales de pruebas y el script de compilación se conservan para el mantenimiento futuro, pero ningún resultado histórico ni compilación sustituye una medición serial, eléctrica, mecánica o de seguridad en el equipo real. Esta documentación no afirma validación física.
