# Modo 3 — rutina original de ciclo colectivo

## Identidad

- Archivo activo: `collective_open_close_original.ino`, de 903 bytes.
- SHA-256: `D92EA4445C63B0D4D78013A6A84B2F8A4D3D1E81056D7E66A922F4764E32EA48`.
- Función: ciclo temporizado original de apertura y cierre colectivos; no es un controlador EMG.

## Funcionamiento

- Controla cinco servos con la biblioteca `ESP32Servo`. Pines en orden pulgar, índice, medio, anular y meñique: GPIO 23, 22, 21, 19 y 18.
- Configura 50 Hz y ordena 0° para abrir y 180° para cerrar.
- Alterna las posiciones con `delay(3000)` e informa el estado por Serial a 115200 baudios.
- No lee GPIO34/35, entradas LO ni botón; tampoco filtra EMG, calibra, clasifica o detecta electrodos sueltos.

## Consideraciones de uso

Los ángulos de 0° y 180° pueden llegar a topes, sobrecargar tendones o forzar articulaciones. Comprueba el recorrido, el montaje, la corriente, la fuente y los límites mecánicos antes de energizar una mano. El retardo bloqueante no permite una respuesta inmediata a una orden externa. Para el controlador EMG alternativo, consulta `../multigesture_led_controller/VERSION.md`.

La compilación solo comprueba que el código puede construirse; no demuestra el funcionamiento físico ni la seguridad del montaje.
