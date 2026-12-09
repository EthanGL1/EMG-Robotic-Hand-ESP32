# Modo 1 — adquisición D3/V3 con OWO 3.2.0

Modo 1 adquiere dos canales AD8232 mediante ESP32 y registra tramas D3/V3 en CSV. No clasifica gestos ni gobierna servos. OWO 3.2.0 identifica la aplicación de Python; D3/V3 identifica el protocolo y firmware.

## Puerto serial

El puerto no está fijado a COM4 ni a un dispositivo específico. El programa enumera adaptadores disponibles y permite elegir cuando hay varios. Las opciones de versión, ayuda y listado de puertos no abren una sesión serial. Usa un solo cliente serial a la vez.

## Señales y protocolo

- Salida flexores: GPIO34; extensores: GPIO35.
- ADC de 12 bits; objetivo configurado de captura pareada de 1 kHz y serial a 921600 baud. La tasa real no se midió en este cierre.
- Las tramas contienen secuencia, timestamp del dispositivo, ADC raw, conversión a mV, skew entre canales, muestras perdidas y CRC-16.
- El protocolo de tarea etiqueta reposo y siete movimientos activos, con ocho repeticiones por defecto y 404 segundos planificados. Son parámetros del protocolo, no una sesión de participante completada.
- El filtrado causal en OWO aplica Butterworth pasa-banda de segundo orden 20–450 Hz, notch de 60 Hz y RMS móvil hacia atrás sobre 150 muestras.
- Las columnas raw y procesadas se separan: emg1_raw, emg2_raw, emg1_filtered_mV y las columnas RMS por canal. El procesamiento es causal y no usa filtfilt; model_prediction queda vacío y no se genera una orden de servos.
- Las salidas nuevas del grabador usan datos/datos_originales/. Los análisis derivados deben guardarse en datos/resultados/.

## Instalación y ejecución

Desde la raíz del repositorio:

~~~powershell
py -3.15 -m venv .venv-modo_1
.\.venv-modo_1\Scripts\Activate.ps1
python -m pip install -r software\dependencias\modo_1.txt
python software\modo_1\doctor.py
python software\modo_1\OWO.py --version
python software\modo_1\OWO.py --help
python software\modo_1\OWO.py --list-ports
~~~

Carga firmware/modo_1/emg_grabar_v3/emg_grabar_v3.ino en el ESP32 correspondiente. Selecciona el puerto que enumere el equipo y cierra Arduino Serial Monitor antes de iniciar OWO. La instalación registrada corresponde a Windows x64 y Python 3.15.2; otros sistemas operativos no se validaron aquí.

## Pruebas y límites

Las pruebas usan tramas seriales sintéticas y fixtures offline. Ejecútalas con los comandos de documentacion/REPRODUCIBILIDAD.md. No se validaron electrodos, cableado, tasa física, calibración analógica, aislamiento eléctrico, actuación, latencia física ni seguridad de uso humano.

Los sketches emg_ad8232_diagnostic y emg_grabar_text_protocol son utilidades independientes. Sus protocolos no son D3/V3 y no sustituyen el grabador principal. El grabador serial histórico de tres columnas tampoco valida CRC ni calidad de una sesión D3/V3.
