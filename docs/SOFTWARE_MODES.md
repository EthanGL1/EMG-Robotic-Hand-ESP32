# Modos de operación y software

## Modo 1 — adquisición principal

`firmware/mode1/emg_grabar_v3/` transmite tramas D3/V3 de dos canales. `software/mode1/OWO.py` inicia el grabador OWO 3.2.0, valida la trama, visualiza la señal y escribe CSV/JSON en `data/raw_csv/`. No se fija COM; se enumeran puertos y se puede especificar uno en tiempo de ejecución. No conecta a servos.

## Modo 1 — utilidades de protocolo anterior

- `firmware/mode1/emg_grabar_text_protocol/` y `software/acquisition/grabar_emg_v2.py` usan protocolo de texto numérico a 921600 baud y guardan CSV raw.
- `firmware/mode1/emg_ad8232_diagnostic/` permite inspeccionar OUT y LO con monitor serial a 115200 baud.
- `software/experimental_protocols/grabar_abrir_cerrar.py` organiza una sesión experimental con protocolo de texto.
- `software/experimental_protocols/owo_multimovement_gui.py` es una GUI de adquisición con protocolo anterior; no sustituye OWO 3.2.0/D3/V3.
- `software/signal_processing/revisar_calidad.py` es una comprobación de señal anterior que se importa desde los programas de protocolo cuando sus dependencias están instaladas.

No combines tasas, serial framing ni firmware entre el D3/V3 y el protocolo numérico.

## Modo 2 — procesamiento y modelos

`revisar_calidad.py` procesa mediciones de protocolo anterior. `software/machine_learning/modelo_emg_torch.py` acepta una ruta CSV opcional, usa `data/raw_csv/*.csv` como búsqueda por defecto y guarda PNG/PT en `data/processed_results/`. Acepta el esquema histórico `etiqueta`/`repeticion` con `mV` o el par `flexores_mV`/`extensores_mV`; no acepta directamente el esquema D3/V3 del Modo 1 y lo rechaza sin convertir etiquetas. Extrae un vector de características por repetición y aplica validación cruzada aleatoria a esa matriz; no divide directamente las filas crudas. El filtrado bidireccional ocurre de forma aislada dentro de cada segmento de movimiento/reposo. La validación exige cuatro repeticiones utilizables por clase para cuatro pliegues e IDs de repetición asociados a una sola clase. Las repeticiones de una misma persona y sesión pueden quedar repartidas entre particiones, por lo que las métricas no demuestran generalización entre sesiones o usuarios.

## Modo 3 — controlador autónomo

`collective_open_close_original` es una rutina original de prueba que alterna cinco servos entre 0° y 180° con pausas de 3 s; no lee EMG, LO ni controla individualmente cada dedo. `multigesture_led_controller` es el único firmware de Modo 3 gobernado por EMG: detecta apertura/cierre colectivo, patrones de medio y pulgar, y actualiza LEDs. Ninguno se comunica con OWO ni usa el modelo Torch. Revisa topes y movimiento mecánico antes de alimentar servos, en especial la rutina original de 0°/180°.
