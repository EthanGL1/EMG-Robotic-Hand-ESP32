# Controlador multigesto Modo 3

Sketch: `control_multigesto.ino`.

## Señales y actuadores

- Entradas EMG AD8232: GPIO34 y GPIO35. No se leen las salidas LO.
- Servos en orden pulgar, índice, medio, anular y meñique: GPIO23, GPIO22, GPIO21, GPIO19 y GPIO18.
- LED de estado: GPIO32, GPIO33, GPIO26, GPIO27 y GPIO14. El cableado reportado conecta ánodos a GPIO y cátodos a GND común; las salidas son activas en HIGH. No se confirmó limitación de corriente integrada.
- ADC de 12 bits, atenuación `ADC_11db`, `analogReadMilliVolts()` y sustracción fija de 1650 mV.

## Operación

El firmware muestrea los dos canales con un objetivo de 1 kHz, aplica cuatro biquads SOS en cascada y extrae una envolvente EMA. La frecuencia real y la diferencia temporal de los canales no se midieron.

La calibración se inicia automáticamente tras 10 s o con `C`. El modo inicial es 4; `2`, `3` y `4` seleccionan modo y detienen el movimiento. `X` detiene y `A` habilita tras la calibración. La salida serial es 115200 baud con telemetría objetivo de 25 Hz. Los valores son objetivos y configuraciones del código.

El clasificador utiliza umbrales y patrones medidos en la calibración. Los modos 3 y 4 pueden reconocer el dedo medio; el modo 4 reconoce el pulgar solo si supera la comprobación interna de separación. No se usa un modelo de machine learning.

Antes de conectar los servos, el control espera 20 decisiones consecutivas de reposo. Este interlock es una condición de software y no garantiza inmovilidad física ni desconecta la alimentación de los actuadores.

## Límites de uso

El firmware no detecta electrodos sueltos mediante LO ni rechaza de forma general una calibración deficiente. Los ángulos, filtros, alimentación, limitación de corriente, cableado, movimiento y calidad de señal requieren verificación en el montaje real. El código fuente no demuestra validación física.
