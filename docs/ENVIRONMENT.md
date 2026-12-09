# Entorno y dependencias

## Firmware

- Arduino CLI y plataforma `esp32:esp32`; los sketches Modo 3 requieren ESP32Servo.
- `firmware/compile_all.ps1` compila los cinco sketches mantenidos con el FQBN `esp32:esp32:esp32` por defecto. La compilación no identifica la variante física de la placa ni carga el binario.
- KiCad CLI se usa para la revisión ERC. Registra versión y resultados por archivo; ERC no equivale a validación del circuito físico.

Versiones observadas y usadas en esta revisión: Arduino CLI 1.6.0, plataforma Espressif `esp32:esp32` 4.0.0, biblioteca ESP32Servo 6.0.0 y KiCad CLI 10.0.7. Compruébalas con `arduino-cli version`, `arduino-cli core list`, `arduino-cli lib list` y `kicad-cli version` antes de comparar resultados entre equipos. El proyecto no las cambia automáticamente.

## Python

Las dependencias se separan por función:

- Modo 1: `software/requirements/mode1.txt` (NumPy, SciPy, Matplotlib, pyserial).
- Herramientas de análisis/modelo anterior: `software/requirements/research-analysis.txt` (pandas, scikit-learn, PyTorch y herramientas de señal/gráficas).

Usa un entorno virtual por manifest. Los pinning y versiones exactas se encuentran en esos archivos. Los comandos de Windows están documentados en `USER_GUIDE.md`; no existe una carpeta de software separada por sistema operativo.

## Salidas y puertos

Las rutas centrales se definen en `software/project_paths.py`. Cada aplicación de adquisición selecciona el puerto en ejecución o permite especificarlo; la enumeración de puertos no implica apertura. Cierra Monitor Serie antes de iniciar un programa que adquiera datos.

Usa el intérprete y las versiones de paquetes especificados por el manifest correspondiente. Registra el entorno y las condiciones en el registro de trabajo privado; esta guía no publica resultados de ejecuciones anteriores.
