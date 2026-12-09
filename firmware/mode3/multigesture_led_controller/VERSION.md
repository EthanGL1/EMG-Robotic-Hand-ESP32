# Modo 3 — controlador multigesto con LEDs

## Fuente y modificaciones

- Fuente prioritaria: paquete externo Mano_EMG_Original_LEDS.zip; no se distribuye en este repositorio.
- SHA-256 del ZIP de origen: `F065696DB87345C3984D6A6153731B6C4AFDE2C45174D493203CBDE133C61925`.
- Miembro del ZIP: `Mano_EMG_Original_LEDS/Mano_EMG_Original_LEDS.ino`, 11 756 bytes, SHA-256 original `D28C9C476F9070BD906665FD7EC45EDB6613674B817F6B1BDAE92EE1D356D34F`.
- El archivo fuente `Mano_EMG_Original_LEDS.ino` coincide byte a byte con el miembro del ZIP.
- El sketch publicado fue renombrado para coincidir con la carpeta Arduino. Cambios funcionales acotados: el interlock de reposo `armado` ahora bloquea la salida hasta 20 decisiones consecutivas de reposo; `Servo.attach()` se ejecuta únicamente al completar ese interlock; los LEDs siguen la clasificación en tiempo de ejecución; la calibración manual conserva el modo 2/3/4 seleccionado; el arranque conserva el modo 4 efectivo por defecto.
- SHA-256 del sketch publicado: `F022AE4544CBFD35CDBD0A319436CFBE6C7B0FCBD8D57AAF551CA686DEDBC920`.
- La fuente ZIP y la carpeta de origen no se modificaron.

## Funciones implementadas

- Dos salidas EMG del AD8232: GPIO34/35. La versión no lee LO+ ni LO−.
- Cinco señales de servo: pulgar/índice/medio/anular/meñique en GPIO23/22/21/19/18. Ángulos abiertos 150°/30°/30°/30°/30° y cerrados 30°/150°/150°/150°/150°; el pulgar invierte el sentido de los otros cuatro.
- Cinco LEDs de estado: reposo GPIO32, puño GPIO33, abrir GPIO26, medio GPIO27, pulgar GPIO14. Cableado reportado: ánodos a GPIO y cátodos a GND común, por lo que las salidas son activas en HIGH. Colores reportados: verde, azul, rojo, blanco y amarillo en ese orden. Los GPIO asignados no confirman componentes ni limitación de corriente integrada; no se reportan resistencias externas de 330 ohmios.
- ADC de 12 bits, atenuación `ADC_11db`, conversión `analogReadMilliVolts()` y sustracción fija de 1650 mV.
- Muestreo de dos canales a un objetivo de 1 kHz mediante espera ocupada; cuatro biquads SOS en cascada y envolvente con EMA de 0.01. Frecuencia real, jitter y diferencia temporal entre canales no se midieron.
- Clasificador interno 2 por umbrales de cierre/apertura; modo 3 agrega patrón calibrado de dedo medio; modo 4 agrega el patrón de pulgar solo si pasa la comprobación interna de separación. No usa una red neuronal entrenada.
- Reposo de calibración de 7 s, tres repeticiones de puño/abrir/medio y tres de pulgar; las fases tienen cuenta regresiva y ventanas temporizadas. Una calibración completa de tiempo activa `listo`, aunque no exista control general de calidad de señal.
- Serie a 115200 baud con telemetría de diagnóstico objetivo de 25 Hz. Comandos: `2`, `3`, `4` seleccionan y detienen; `C` calibra; `X` detiene; `A` habilita si la calibración terminó.
- Inicio automático tras 10 s; los actuadores se habilitan luego de calibración completa. El estado ARMADO requiere 20 ciclos de reposo a la frecuencia de decisión objetivo de 100 Hz, aproximadamente 200 ms configurados. Estas tasas son objetivos derivados del código, no medidas de placa.

## Límites de seguridad y validación

El BOOT detiene señales PWM; `Servo.detach()` no corta la alimentación de los servos. El firmware espera 20 decisiones de reposo antes de conectar PWM, pero esa secuencia de software no garantiza inmovilidad física ni desenergiza los actuadores. Los indicadores son salidas GPIO, no un paro eléctrico. Esta versión carece de detección de electrodos sueltos por LO. Los umbrales globales de puño/reposo no rechazan calibraciones deficientes; los filtros, ángulos, BOM, cableado, movimiento y calidad de señal necesitan validación separada. El sketch no se cargó ni se probó con hardware.
