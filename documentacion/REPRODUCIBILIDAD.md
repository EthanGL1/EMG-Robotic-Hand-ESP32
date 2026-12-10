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

Proporciona localmente un archivo con uno de los esquemas admitidos en [datos y modelos](DATOS_Y_MODELOS.md). El único conjunto sEMG publicado son las 24 submuestras equilibradas, con autorización confirmada por el propietario. Esta autorización no confirma anonimización, aprobación ética ni generalización entre participantes; agrupa las submuestras por registro de origen y consulta [Privacidad y datos](PRIVACIDAD_Y_DATOS.md).

## Firmware y archivos reproducibles

`firmware/FIRMWARE_ACTIVO.md` y `SHA256SUMS.txt` permiten identificar las fuentes actuales. `diseno_3d/MANIFEST.csv` identifica las mallas distribuidas; la carpeta contiene una selección parcial, sin perfil de laminado universal ni G-code.

Los scripts de mantenimiento y el script de compilación se conservan para consulta, pero una compilación no sustituye una medición serial, eléctrica, mecánica o de seguridad en el equipo real. Esta documentación no afirma validación física.

## Pruebas y manifiestos

Con el entorno de análisis instalado, ejecuta las suites desde la raíz:

```bash
python -m unittest discover -s herramientas/pruebas -v
python -m unittest discover -s software/aprendizaje_automatico/pruebas -v
python -m unittest discover -s software/modo_1/grabacion_emg_v3/pruebas -v
bash firmware/pruebas/control_adaptativo/run_tests.sh
python herramientas/build_release_manifests.py --check
sha256sum --check SHA256SUMS.txt
```

GitHub Actions repite las comprobaciones al abrir o actualizar un pull request y en pushes a `main` o ramas `codex/**`. Las pruebas del controlador adaptativo usan señales sintéticas y una placa simulada; el workflow no procesa los CSV sEMG ni publica tablas de clasificación. Para añadir archivos autorizados, actualiza el manifiesto y los hashes con `python herramientas/build_release_manifests.py`, revisa el diff y confirma que el archivo está permitido por el filtro de publicación.
