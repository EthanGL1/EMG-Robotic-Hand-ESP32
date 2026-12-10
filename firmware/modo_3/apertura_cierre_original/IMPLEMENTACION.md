# Ciclo colectivo Modo 3

Sketch: `apertura_cierre_original.ino`.

## Funcionamiento

- Controla cinco servos con `ESP32Servo`, conectados en orden pulgar, índice, medio, anular y meñique a GPIO23, GPIO22, GPIO21, GPIO19 y GPIO18.
- Configura 50 Hz, ordena 0° para abrir y 180° para cerrar y alterna las posiciones cada 3 s.
- Informa el estado por Serial a 115200 baudios.
- No lee señales EMG ni LO, y no calibra ni clasifica gestos.

Los extremos angulares pueden alcanzar topes, sobrecargar tendones o forzar articulaciones. Comprueba recorrido, montaje, corriente, fuente y límites mecánicos antes de energizar una mano. El retardo bloqueante no permite responder de inmediato a una orden externa.
