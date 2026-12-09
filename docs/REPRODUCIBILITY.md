# Reproducibilidad

## Firmware y software

Desde la raíz del repositorio, revisa los hashes de `firmware/CATALOGO_VERSIONES.md`, instala por separado los manifests de `software/requirements/` y ejecuta:

```powershell
python -B -m unittest discover -s software/mode1/grabacion_emg_v3/tests -p test_grabador_emg_v3.py -v
python -B -m unittest discover -s tools/tests -p "test_*.py" -v
powershell -ExecutionPolicy Bypass -File firmware/compile_all.ps1
python software/mode1/OWO.py --version
python software/mode1/OWO.py --help
python software/mode1/OWO.py --list-ports
```

La enumeración de puertos no abre un puerto. No se programa automáticamente ninguna placa.

## Archivos de datos

Los cinco CSV raw están en `data/raw_csv/`. Su esquema, filas físicas, tamaño y SHA-256 se registran en `data/raw_csv/README.md`. Para verificar integridad, regenera `SHA256SUMS.txt`/`docs/PUBLIC_RELEASE_MANIFEST.csv` mediante `tools/build_release_manifests.py` después de preparar el índice Git y compara los hashes con el checkpoint de publicación.

Datos nuevos y productos de análisis deben conservar fuente, versión de herramienta, filtros, unidades, parámetros, fecha y método de partición. El análisis PyTorch agrupa filas de un mismo registro en pliegues, por lo que no debe usarse para afirmar desempeño entre sesiones o participantes. No hay modelo conectado al firmware ni resultados nuevos calculados en esta consolidación.

## Reproducción geométrica y electrónica

`cad/stl/MANIFEST.csv` enumera las mallas verificadas; `cad/stl/PRINTING_GUIDE.md` ofrece solo pasos generales. No hay perfil de laminado, G-code, escala verificada ni validación de ensamble. KiCad ERC se ejecuta por cada `.kicad_sch`; el resultado debe conservar conteo de errores/avisos y no se interpreta como seguridad eléctrica.

## Límites experimentales

Las tasas de muestreo/decisión, temporizadores, baud y ángulos escritos en el firmware son configuraciones. La compilación y los tests offline no prueban la tasa física, sincronía de canales, posición real de servos, carga, latencia mecánica, aislamiento, ajuste o uso humano.
