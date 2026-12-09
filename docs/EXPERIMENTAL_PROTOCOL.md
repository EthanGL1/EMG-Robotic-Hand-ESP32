# Protocolo experimental

## Adquisición D3/V3 y OWO 3.2.0

La configuración del software es dos canales EMG, baudios 921600, objetivo pareado de 1 kHz. OWO 3.2.0 programa reposo inicial/calibración, reposo por repetición, siete etiquetas activas con ocho repeticiones por defecto y cierre de sesión. Es una configuración del protocolo; no describe una sesión nueva completada ni tasa física observada.

Firmware D3/V3 transmite secuencia, timestamp, ADC, conversión mV, diferencia temporal entre canales, misses y CRC-16. El grabador conserva archivos parciales ante interrupción y escribe metadatos JSON. No controla servos.

## Protocolo anterior

`grabar_emg_v2.py` usa texto numérico 921600 baud con 6 movimientos × 8 repeticiones, orden aleatorio y 3 s de descanso/movimiento según fuente. `owo_multimovement_gui.py` implementa un flujo gráfico anterior con clases y tiempos propios. Úsalos solo con firmware/protocolo compatible; no reemplazan OWO D3/V3.

## Calibración Modo 3

- Original: no hay protocolo EMG ni calibración; el sketch alterna los cinco servos entre 0° y 180° y espera 3 s entre órdenes. Es una rutina de movimiento, no un controlador de gesto.
- Multigesto actualizado: 10 s de espera automática; 7 s basal, tres repeticiones de puño, abrir y medio y tres repeticiones de pulgar. Al terminar, se habilita automáticamente. Medio y pulgar tienen comprobaciones internas; no existe una regla general de rechazo basal/puño/abrir.

No se registró una prueba con electrodos/placa durante esta entrega. Para reproducir un estudio, registra lote de electrodos, colocación, operador, descanso, configuración exacta de firmware, participante/sesión, código, filtros, temperatura y motivos de exclusión bajo el procedimiento ético aplicable.
