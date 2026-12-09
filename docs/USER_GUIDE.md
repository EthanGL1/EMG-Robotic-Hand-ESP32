# Guía de uso

Esta guía describe pasos de software en Windows y herramientas equivalentes para otros sistemas. No sustituye el esquema o la verificación del hardware real.

## 1. Preparar Python para Modo 1

Instala una versión de Python compatible con el manifest `software/requirements/mode1.txt`. Desde la raíz del repositorio:

```powershell
py -3.15 -m venv .venv-mode1
.\.venv-mode1\Scripts\python.exe -m pip install --upgrade pip
.\.venv-mode1\Scripts\python.exe -m pip install -r software\requirements\mode1.txt
.\.venv-mode1\Scripts\python.exe software\mode1\doctor.py
.\.venv-mode1\Scripts\python.exe software\mode1\OWO.py --version
.\.venv-mode1\Scripts\python.exe software\mode1\OWO.py --help
.\.venv-mode1\Scripts\python.exe software\mode1\OWO.py --list-ports
```

Los últimos tres comandos muestran información y enumeran puertos sin abrir una sesión serial. Un puerto no se fija en el código: selecciona el ESP32 detectado o especifica `--port` al iniciar una grabación. Usa un cable USB de datos y cierra el Monitor Serie mientras el grabador controla el puerto.

## 2. Capturar datos

Carga `firmware/mode1/emg_grabar_v3/emg_grabar_v3.ino` desde Arduino IDE o CLI y ejecuta:

```powershell
.\.venv-mode1\Scripts\python.exe software\mode1\OWO.py
```

El destino predeterminado es `data/raw_csv/`. Los nuevos CSV locales no están autorizados automáticamente para publicación: Git ignora grabaciones no incluidas explícitamente en el inventario de publicación. Conserva consentimiento, procedencia y metadatos fuera del repo público cuando corresponda.

## 3. Compilar firmware

Instala Arduino CLI, la plataforma ESP32 y ESP32Servo; luego ejecuta:

```powershell
arduino-cli core install esp32:esp32
arduino-cli lib install ESP32Servo
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
```

La compilación no carga firmware. Para programar o conectar hardware se debe revisar por separado la placa, las señales y la alimentación.

## 4. Ejecutar análisis Modo 2

Crea un entorno separado de análisis con CPython 3.12.x. Evalúa calidad o ejecuta el modelo offline con ruta explícita:

```powershell
py -3.12 -m venv .venv-research
.\.venv-research\Scripts\python.exe -m pip install -r software\requirements\research-analysis.txt
.\.venv-research\Scripts\python.exe software\signal_processing\revisar_calidad.py
.\.venv-research\Scripts\python.exe software\machine_learning\modelo_emg_torch.py data\raw_csv\emg_dual_20261124_174114.csv
```

Los gráficos y pesos derivados se guardan en `data/processed_results/`. El modelo no se comunica con el firmware. Admite CSV históricos con `etiqueta`/`repeticion` y `mV` o `flexores_mV`/`extensores_mV`; el esquema D3/V3 actual no es compatible de forma directa y el programa explica el bloqueo sin remapear etiquetas. Cada clase necesita al menos cuatro repeticiones utilizables. La validación cruzada separa vectores de rasgos por repetición; no separa grupos de persona o sesión y no estima generalización entre ellas.

## 5. Operación Modo 3

Solo `multigesture_led_controller` lee EMG para clasificar gestos: usa calibración automática después de 10 s; comandos seriales `2`, `3` y `4` seleccionan modo interno y paran la señal PWM; `C` vuelve a calibrar; `X` detiene; `A` habilita tras una calibración completa. Tras habilitar, el controlador espera 20 decisiones consecutivas de reposo antes de conectar PWM. El modo por defecto es 4. Este interlock no sustituye una parada eléctrica y no garantiza que la mano permanezca inmóvil al conectar PWM. `collective_open_close_original` alterna automáticamente entre 0° y 180° cada 3 s; no lee EMG/LO ni detecta un botón de parada. No lo uses con una mano montada antes de comprobar que los extremos angulares sean seguros. Los sketches son independientes y no comparten configuración eléctrica comprobada.

BOOT y `Servo.detach()` no son cortes de potencia. Antes de cualquier prueba, desconecta alimentación, comprueba conexiones y libera los dedos/tendones de obstáculos. No uses electrodos sobre una persona como parte de una prueba de software.
