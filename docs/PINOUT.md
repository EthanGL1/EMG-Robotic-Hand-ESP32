# Mapa de pines por sketch

Las asignaciones se leen del firmware. Describen el código fuente y no verifican conectores, continuidad ni el cableado de una placa concreta.

| Implementación | EMG OUT | LO+ | LO− | Servos (pulgar/índice/medio/anular/meñique) | LEDs (reposo/puño/abrir/medio/pulgar) | BOOT | Serie |
|---|---|---|---|---|---|---:|---:|
| Modo 1 D3/V3 | GPIO34 / GPIO35 | No leído | No leído | — | — | — | 921600 baud |
| Modo 1 AD8232 diagnóstico | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | — | — | — | 115200 baud |
| Modo 1 texto numérico | GPIO34 / GPIO35 | No leído | No leído | — | — | — | 921600 baud |
| Modo 3 original: ciclo de servos | No leído | No leído | No leído | 23 / 22 / 21 / 19 / 18 | — | — | 115200 baud |
| Modo 3 actualizado: control EMG multigesto | GPIO34 / GPIO35 | No leído | No leído | 23 / 22 / 21 / 19 / 18 | 32 / 33 / 26 / 27 / 14 | GPIO0 | 115200 baud |

## Diferencias eléctricas que requieren atención

- No conectes simultáneamente LO+ o LO− a GPIO32/33/26 si se está ejecutando el controlador LED que configura esos pines como salidas digitales. GPIO27 y GPIO14 también están asignados a LEDs en esa versión.
- El sketch actualizado no detecta la condición de electrodo suelto por LO. La ausencia de un LED de estado no confirma que el electrodo esté bien conectado.
- La versión original de ciclo no tiene entradas EMG ni señales LO. La utilidad de diagnóstico del Modo 1 sí usa LO en su propio sketch y no debe conectarse simultáneamente con los LEDs del controlador actualizado.
- Ambos controladores Modo 3 mueven los cinco servos en colectivo; no hay un canal independiente por dedo. El ciclo original usa 0° y 180°, que pueden alcanzar topes mecánicos y requieren comprobar el mecanismo antes de alimentarlo.
- GPIO0 es el botón BOOT/entrada de control del firmware EMG actualizado. No desconecta la fuente de servos y no es un paro de emergencia eléctrico. El sketch original de ciclo no lee BOOT.
- El controlador LED usa posiciones de servo diferentes para el pulgar: abierto 150°, cerrado 30°; los otros dedos usan abierto 30°, cerrado 150°. El sentido mecánico no se ha verificado.

## Alimentación y conectores

El código no identifica el SKU de la placa ni los breakout AD8232. Confirma serigrafía, rango de OUT, SDN, conectores, límites ADC y fuente antes de conectar. Alimenta servos desde una fuente dimensionada para sus corrientes de arranque/bloqueo; no uses 3V3 del ESP32. `Servo.detach()` cesa la señal PWM, pero no corta la alimentación externa.
