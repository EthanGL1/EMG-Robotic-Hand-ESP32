# Reproducibilidad

Ejecuta los comandos desde la raíz del repositorio. Usa una copia de trabajo limpia y entornos virtuales separados para Modo 1 y análisis. Los resultados y los informes temporales deben permanecer fuera del árbol público.

## Entorno Python

Para Modo 1, usa CPython 3.15.x, que coincide con el entorno registrado para `software/requirements/mode1.txt`. El análisis exploratorio conserva un entorno independiente compatible con CPython 3.12.x y `research-analysis.txt`.

    py -3.15 -m venv .venv-mode1
    .\.venv-mode1\Scripts\Activate.ps1
    python -m pip install -r software/requirements/mode1.txt
    python -m pip check
    python software/mode1/doctor.py
    python software/mode1/OWO.py --version
    python software/mode1/OWO.py --help
    python software/mode1/OWO.py --list-ports

El listado de puertos no abre una conexión serial. Para análisis offline, crea otro entorno e instala software/requirements/research-analysis.txt. No ejecutes el análisis con un archivo que no tenga autorización de uso.

Para el modo de análisis, usa CPython 3.12.x y el archivo de dependencias separado:

    py -3.12 -m venv .venv-research
    .\.venv-research\Scripts\python.exe -m pip install -r software/requirements/research-analysis.txt
    .\.venv-research\Scripts\python.exe -m pip check

## Sintaxis, pruebas y compilación

    python -m compileall -q software tools
    .\.venv-mode1\Scripts\python.exe -B -m unittest discover -s software/mode1/grabacion_emg_v3/tests -p test_grabador_emg_v3.py -v
    .\.venv-research\Scripts\python.exe -B -m unittest discover -s software/machine_learning/tests -p "test_*.py" -v
    .\.venv-mode1\Scripts\python.exe -B -m unittest discover -s tools/tests -p "test_*.py" -v
    powershell -ExecutionPolicy Bypass -File firmware/compile_all.ps1

La compilación genera binarios locales y no programa la placa. Las pruebas automatizadas no activan hardware ni abren un puerto COM.

## Alcance y criterios de aceptación

- `test_grabador_emg_v3.py` verifica el protocolo, las rutas, la captura y la exportación con datos sintéticos; no requiere un ESP32 ni abre puertos seriales.
- `software/machine_learning/tests/` verifica los esquemas CSV admitidos/rechazados, la relación clase/repetición, el mínimo por pliegue y las transformaciones de rasgos con datos sintéticos; no entrena ni publica un modelo.
- `tools/tests/` verifica el filtro de publicación del manifiesto, la resolución de rutas de software y las condiciones estáticas documentadas del firmware.
- Aceptación: cada comando termina con código de salida cero y la suite informa cero fallos. Un resultado satisfactorio solo cubre el alcance sintético o estático indicado arriba.
- `compile_all.ps1` debe completar los cinco sketches mantenidos sin cargar código. La verificación física, serial, eléctrica y mecánica queda fuera de estas pruebas.

## KiCad y mallas

    kicad-cli sch erc --severity-all --format json --output "$env:TEMP/emg-mode3-erc.json" "hardware/kicad/current_multigesture/esquematico de la mano.kicad_sch"

Guarda el informe ERC bajo TEMP y no lo añadas al repositorio. Trata las violaciones de KiCad como pendientes de revisión; ERC no valida cableado físico ni seguridad. Verifica también las dos hojas históricas con la misma orden si necesitas reproducir su estado.

## CSV, STL y manifiestos

Los cinco CSV originales y las 23 mallas se mantienen por su ruta y SHA-256 registrados. Para verificar los archivos:

    Get-Content SHA256SUMS.txt | ForEach-Object { $parts = $_ -split '  ', 2; $actual = (Get-FileHash -LiteralPath $parts[1] -Algorithm SHA256).Hash.ToLower(); if ($actual -ne $parts[0]) { throw "Checksum mismatch: $($parts[1])" } }
    python cad/stl/tools/verify_meshes.py
    git diff --check

El generador usa el índice Git. Revisa el contenido y prepara solo las rutas aprobadas antes de regenerar:

    git add README.md docs hardware software firmware cad data tools
    python tools/build_release_manifests.py
    git add docs/PUBLIC_RELEASE_MANIFEST.csv SHA256SUMS.txt

Los nuevos CSV de grabación, metadatos privados, modelos .pt/.pth, resultados derivados, logs, cachés, reportes ERC e informes de ejecución no forman parte del paquete público.

## Recuperación de versiones

Selecciona el commit o rama con git log, docs/HISTORICAL_VERSION_TRACEABILITY.md y firmware/CATALOGO_VERSIONES.md. Verifica SHA256SUMS.txt antes de usar una copia histórica y trabaja en un branch separado; no copies versiones retiradas encima de las activas.
