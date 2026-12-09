# Reproducibilidad

Los comandos de ejemplo se ejecutan desde la raíz del repositorio. Mantén entornos Python separados para la adquisición del Modo 1 y el análisis offline; usa las versiones y dependencias indicadas en `software/dependencias/`.

## Entorno de adquisición

```powershell
py -3.15 -m venv .venv-modo_1
.\.venv-modo_1\Scripts\python.exe -m pip install -r software\dependencias\modo_1.txt
.\.venv-modo_1\Scripts\python.exe software\modo_1\doctor.py
.\.venv-modo_1\Scripts\python.exe software\modo_1\OWO.py --list-ports
```

La enumeración no abre un puerto. Selecciona el puerto del ESP32 al ejecutar la captura y cierra el monitor serial antes de abrirlo desde OWO.

## Análisis offline

```powershell
py -3.12 -m venv .venv-analisis
.\.venv-analisis\Scripts\python.exe -m pip install -r software\dependencias\analisis_investigacion.txt
.\.venv-analisis\Scripts\python.exe software\aprendizaje_automatico\modelo_emg_torch.py RUTA_LOCAL_A_CSV_AUTORIZADO
```

Proporciona un archivo con uno de los esquemas admitidos en [datos y modelos](DATOS_Y_MODELOS.md). Los cinco CSV autorizados están publicados en `datos/datos_originales/`; la publicación no asigna licencia de reutilización ni reemplaza las aprobaciones que pueda requerir un nuevo análisis.

## Firmware y archivos reproducibles

El catálogo de firmware y `SHA256SUMS.txt` permiten identificar las fuentes activas. `diseno_3d/MANIFEST.csv` identifica las mallas distribuidas; la carpeta contiene una selección parcial, sin perfil de laminado universal ni G-code.

Los scripts funcionales de pruebas y el script de compilación se conservan para el mantenimiento futuro, pero ningún resultado histórico ni compilación sustituye una medición serial, eléctrica, mecánica o de seguridad en el equipo real. Esta documentación no afirma validación física.
