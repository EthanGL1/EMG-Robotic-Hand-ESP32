# Guía de uso

Esta guía describe pasos de software en Windows y herramientas equivalentes para otros sistemas. No sustituye el esquema o la verificación del hardware real.

## 1. Preparar Python para Modo 1

Instala una versión de Python compatible con el archivo `software/dependencias/modo_1.txt`. Desde la raíz del repositorio:

```powershell
py -3.15 -m venv .venv-modo_1
.\.venv-modo_1\Scripts\python.exe -m pip install --upgrade pip
.\.venv-modo_1\Scripts\python.exe -m pip install -r software\dependencias\modo_1.txt
.\.venv-modo_1\Scripts\python.exe software\modo_1\doctor.py
.\.venv-modo_1\Scripts\python.exe software\modo_1\OWO.py --version
.\.venv-modo_1\Scripts\python.exe software\modo_1\OWO.py --help
.\.venv-modo_1\Scripts\python.exe software\modo_1\OWO.py --list-ports
```

Los últimos tres comandos muestran información y enumeran puertos sin abrir una sesión serial. Un puerto no se fija en el código: selecciona el ESP32 detectado o especifica `--port` al iniciar una grabación. Usa un cable USB de datos y cierra el Monitor Serie mientras el grabador controla el puerto.

## 2. Capturar datos

Carga `firmware/modo_1/emg_grabar_v3/emg_grabar_v3.ino` desde Arduino IDE o CLI y ejecuta:

```powershell
.\.venv-modo_1\Scripts\python.exe software\modo_1\OWO.py
```

El destino predeterminado de las capturas originales es `datos/datos_originales/`; los CSV de esa carpeta quedan ignorados por Git. El único conjunto EMG publicado son las 24 submuestras equilibradas de [datos/muestras_equilibradas](../datos/muestras_equilibradas/README.md). No añadas otras capturas al repositorio sin permisos que cubran el uso y la redistribución previstos. Consulta [Privacidad y datos](PRIVACIDAD_Y_DATOS.md).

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
py -3.12 -m venv .venv-analisis
.\.venv-analisis\Scripts\python.exe -m pip install -r software\dependencias\analisis_investigacion.txt
.\.venv-analisis\Scripts\python.exe software\procesamiento_senales\revisar_calidad.py
.\.venv-analisis\Scripts\python.exe software\aprendizaje_automatico\modelo_emg_torch.py RUTA_LOCAL_A_CSV_AUTORIZADO
```

Los gráficos y pesos derivados se guardan en `datos/resultados/`. El modelo no se comunica con el firmware. Admite CSV con `etiqueta`/`repeticion` y `mV` o `flexores_mV`/`extensores_mV`; el protocolo D3/V3 usa otro esquema y no se convierte automáticamente. Cada clase necesita al menos cuatro repeticiones utilizables. La validación cruzada separa vectores de rasgos por repetición; no separa grupos de persona o sesión y no estima generalización entre ellas.

## 5. Operación Modo 3

Solo `control_multigesto` lee EMG para clasificar gestos: usa calibración automática después de 10 s; comandos seriales `2`, `3` y `4` seleccionan modo interno y paran la señal PWM; `C` vuelve a calibrar; `X` detiene; `A` habilita tras una calibración completa. Tras habilitar, el controlador espera 20 decisiones consecutivas de reposo antes de conectar PWM. El modo por defecto es 4. Este interlock no garantiza que la mano permanezca inmóvil al conectar PWM. `apertura_cierre_original` alterna automáticamente entre 0° y 180° cada 3 s; no lee EMG/LO. No lo uses con una mano montada antes de comprobar que los extremos angulares sean seguros. Los sketches son independientes y no comparten configuración eléctrica comprobada.

Antes de trabajar en el montaje, desconecta físicamente la alimentación, comprueba conexiones y libera los dedos y tendones de obstáculos. No uses electrodos sobre una persona como parte de una prueba de software.
