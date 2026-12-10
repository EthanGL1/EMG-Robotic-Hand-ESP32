# Protocolo experimental

## Adquisición D3/V3 y OWO 3.2.0

La configuración del software es dos canales EMG, baudios 921600, objetivo pareado de 1 kHz. OWO 3.2.0 programa reposo inicial/calibración, reposo por repetición, siete etiquetas activas con ocho repeticiones por defecto y cierre de sesión. Es una configuración del protocolo; no describe una sesión nueva completada ni tasa física observada.

Firmware D3/V3 transmite secuencia, timestamp, ADC, conversión mV, diferencia temporal entre canales, misses y CRC-16. El grabador conserva archivos parciales ante interrupción y escribe metadatos JSON. No controla servos.

## Captura de texto numérico

`grabar_emg_v2.py` usa texto numérico a 921600 baud con 6 movimientos × 8 repeticiones, orden aleatorio y 3 s de descanso/movimiento según el código. `owo_multimovement_gui.py` implementa un flujo gráfico con clases y tiempos propios. Úsalos solo con firmware y protocolo compatibles; no sustituyen OWO D3/V3.

## Calibración Modo 3

- Ciclo colectivo: no hay protocolo EMG ni calibración; el sketch alterna los cinco servos entre 0° y 180° y espera 3 s entre órdenes. Es una rutina de movimiento, no un controlador de gesto.
- Multigesto: 10 s de espera automática; 7 s basal, tres repeticiones de puño, abrir y medio y tres repeticiones de pulgar. Al terminar, se habilita automáticamente. Medio y pulgar tienen comprobaciones internas; no existe una regla general de rechazo basal/puño/abrir.

Para reproducir un estudio, registra lote de electrodos, colocación, operador, descanso, configuración exacta de firmware, participante/sesión seudonimizada, código, filtros, temperatura y motivos de exclusión según el protocolo ético aplicable.
