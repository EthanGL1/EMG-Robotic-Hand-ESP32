# Mapa de pines por firmware y esquemático

Las columnas de firmware se leen del código fuente. La columna KiCad describe la hoja actual del Modo 3. Ninguna tabla verifica la continuidad de un montaje.

| Implementación | EMG OUT | LO+ / LO− | Servos: pulgar/índice/medio/anular/meñique | LEDs: color, función y GPIO | Serie |
|---|---|---|---|---|---:|
| Modo 1 D3/V3 | GPIO34 / GPIO35 | No leído | — | — | 921600 baud |
| Modo 1 diagnóstico AD8232 | GPIO34 / GPIO35 | GPIO32 / GPIO18; GPIO33 / GPIO19 | — | — | 115200 baud |
| Modo 1 texto numérico | GPIO34 / GPIO35 | No leído | — | — | 921600 baud |
| Modo 3 ciclo colectivo | No leído | No leído | GPIO23 / GPIO22 / GPIO21 / GPIO19 / GPIO18 | — | 115200 baud |
| Modo 3 multigesto | GPIO34 / GPIO35 | No leído | GPIO23 / GPIO22 / GPIO21 / GPIO19 / GPIO18 | Verde reposo GPIO32; azul puño GPIO33; rojo abrir GPIO26; blanco medio GPIO27; amarillo pulgar GPIO14 | 115200 baud |
| Modo 3 control adaptativo (experimental) | GPIO34 / GPIO35 | Desactivado por defecto; propuesta GPIO32/33 y GPIO25/26 | GPIO23 / GPIO22 / GPIO21 / GPIO19 / GPIO18 | No usa LED | 115200 baud |
| Hoja KiCad vigente | GPIO34 / GPIO35 | LO y SND no conectados | GPIO23 / GPIO22 / GPIO21 / GPIO19 / GPIO18 | Ánodos a GPIO32/33/26/27/14; cátodos a GND común | No aplica |

## Restricciones de conexión

- La hoja y el firmware conectan ánodos LED a sus GPIO y cátodos a GND común; el nivel activo es HIGH. El mapa de colores fue reportado por el usuario, pero no se identificaron modelo ni limitadores internos.
- No se reportan resistencias externas de 330 ohmios. No energices LED desnudos sin limitar corriente. Si el módulo incluye resistencias, verifica su ficha o topología antes de conectar.
- Modo 3 multigesto configura GPIO32, GPIO33, GPIO26, GPIO27 y GPIO14 como salidas LED. No conectes señales LO de otro módulo a esos pines al usar este firmware.
- El candidato `control_adaptativo_emg` propone GPIO32/33/25/26 para LO, lo que choca con los LED actuales en GPIO32/33/26. LO está desactivado por defecto; no habilitarlo ni cargar el candidato sobre la mano sin cambiar y verificar cableado y esquema.
- El candidato conserva el sentido angular invertido del pulgar: abierto 150°, cerrado 30°; los otros cuatro dedos usan abierto 30° y cerrado 150°. Son valores de software sin comprobación de topes.
- El firmware multigesto no lee LO y no detecta electrodos sueltos. Un LED apagado no confirma contacto adecuado.
- El ciclo colectivo de Modo 3 no lee EMG ni LO; ordena 0° y 180° a los cinco servos con pausas de 3 s. Comprueba límites mecánicos en una prueba de banco sin potencia antes de conectar la mano.
- Alimenta los servos desde una fuente separada dimensionada y protegida para los servos reales; no uses la alimentación lógica del ESP32. El esquema no demuestra capacidad de corriente, protección, aislamiento ni seguridad.
- Los ángulos son valores de código, no posiciones mecánicas verificadas. El pulgar tiene sentido invertido respecto de los otros cuatro dedos.
