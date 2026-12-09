# Arquitectura del sistema

Modo 1 adquiere dos canales sEMG y guarda la sesión en el ordenador. Modo 3 es un controlador autónomo separado. El firmware multigesto combina apertura/cierre colectivos con patrones calibrados del dedo medio y el pulgar; no ofrece control independiente arbitrario de todos los dedos. La salida de Modo 1 no gobierna servos en tiempo real.

~~~mermaid
flowchart LR
  flexor[AD8232 flexores] -->|OUT GPIO34| acquisition[ESP32 Modo 1 D3/V3]
  extensor[AD8232 extensores] -->|OUT GPIO35| acquisition
  acquisition -->|USB UART 921600 baud| owo[OWO Python 3.2.0]
  owo --> raw[data raw CSV]
  raw --> offline[Análisis offline]
  offline --> processed[Resultados procesados]

  channel_a[Canal EMG A] -->|OUT GPIO34| hand[ESP32 controlador EMG Modo 3]
  channel_b[Canal EMG B] -->|OUT GPIO35| hand
  hand -->|GPIO23 22 21 19 18| servo[Cinco servos colectivos]
  hand -->|GPIO32 33 26 27 14| indicators[LEDs del firmware actualizado]
  cycle[Sketch original temporizado, sin EMG] -->|GPIO23 22 21 19 18| servo
  supply[Alimentación separada] --> servo
~~~

La tabla de pines de cada sketch aparece en docs/PINOUT.md. El controlador EMG actualizado lee GPIO34/35 y usa GPIO32/33/26/27/14 como LEDs. Espera 20 decisiones consecutivas de reposo antes de conectar PWM; esta compuerta de software no demuestra inmovilidad ni corta la energía de los actuadores. El sketch original no lee sensores y alterna los servos entre 0° y 180°; verifica los topes mecánicos antes de cualquier uso. No alimentes los servos desde el riel lógico ESP32; GPIO0 y `Servo.detach()` no cortan la alimentación de los actuadores.
