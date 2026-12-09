# Modo 3 — rutina original de ciclo colectivo

## Procedencia e identidad

- Fuente seleccionada: `mano abrir cerrar windows/mano abrir cerrar originalisimo/mano_abrir_cerrar/mano_abrir_cerrar.ino`, entregada en la carpeta local de reconciliación.
- La copia de este repositorio coincide byte por byte con la fuente local. SHA-256: `D92EA4445C63B0D4D78013A6A84B2F8A4D3D1E81056D7E66A922F4764E32EA48`.
- El archivo homónimo EMG de 12 390 bytes que estaba en la rama antes de esta reconciliación era una versión distinta; se conserva en el historial Git y no se presenta como esta fuente.
- Nombre de sketch compatible con Arduino IDE/CLI: `collective_open_close_original.ino`.

## Función implementada

- Controla cinco servos mediante `ESP32Servo`; pines en orden pulgar, índice, medio, anular y meñique: GPIO 23, 22, 21, 19 y 18.
- Configura 50 Hz y ordena todos los servos a 0° como posición `abierto` y luego a 180° como posición `cerrado`.
- Alterna apertura y cierre con `delay(3000)` entre órdenes e imprime el estado por Serial a 115200 baud.
- No lee GPIO34/35 ni entradas LO; no realiza filtrado EMG, calibración, clasificación, detección de electrodo suelto ni parada por botón.

## Consideraciones de uso

Esta rutina demuestra un ciclo de señal para cinco servos. Los ángulos 0° y 180° pueden llevar un servo hasta un tope, sobrecargar tendones o forzar una articulación. No la ejecutes con la mano ensamblada y alimentada hasta comprobar por separado recorrido, montaje, corriente, fuente y límites mecánicos. El retardo bloqueante no ofrece parada sensible a entrada durante el ciclo. No es el controlador EMG vigente; consulta `../multigesture_led_controller/VERSION.md` para esa implementación.

La compilación confirma solo que el sketch puede construirse con el core ESP32 y `ESP32Servo`. No se cargó a una placa ni se probó el movimiento físico.
