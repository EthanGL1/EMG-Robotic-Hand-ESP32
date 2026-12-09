# Entorno y dependencias

## Firmware

- Arduino CLI y plataforma `esp32:esp32`; los sketches Modo 3 requieren ESP32Servo.
- `firmware/compile_all.ps1` compila los cinco sketches mantenidos con el FQBN `esp32:esp32:esp32` por defecto. La compilación no identifica la variante física de la placa ni carga el binario.
- KiCad CLI se usa para la revisión ERC. Registra versión y resultados por archivo; ERC no equivale a validación del circuito físico.

## Python

Las dependencias se separan por función:

- Modo 1: `software/requirements/mode1.txt` (NumPy, SciPy, Matplotlib, pyserial).
- Herramientas de análisis/modelo anterior: `software/requirements/legacy-research.txt` (pandas, scikit-learn, PyTorch y herramientas de señal/gráficas).

Usa un entorno virtual por manifest. Los pinning y versiones exactas se encuentran en esos archivos. Los comandos de Windows están documentados en `USER_GUIDE.md`; no existe una carpeta de software separada por sistema operativo.

## Salidas y puertos

Las rutas centrales se definen en `software/project_paths.py`. Cada aplicación de adquisición selecciona el puerto en ejecución o permite especificarlo; la enumeración de puertos no implica apertura. Cierra Monitor Serie antes de iniciar un programa que adquiera datos.

La versión comprobada de Python y los resultados de `pip check`, tests y compilación se registran en `docs/checkpoints/CHECKPOINT_29_RECONCILIATION.md`. No instales versiones de paquetes en el entorno del usuario como parte de esta guía sin revisar el manifest correspondiente.
