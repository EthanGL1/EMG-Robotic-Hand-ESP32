# Arquitectura del sistema

Modo 1 captura señales y las guarda en el ordenador. Modo 3 implementa un controlador colectivo separado. La salida de Modo 1 no gobierna servos en tiempo de ejecución.

```mermaid
flowchart LR
  A1[AD8232 flexores] -->|OUT GPIO34| E1[ESP32 Modo 1 D3/V3]
  A2[AD8232 extensores] -->|OUT GPIO35| E1
  E1 -->|USB/UART 921600 baud, tramas D3/V3| P1[OWO Python]
  P1 --> C1[CSV/JSON de sesión]

  B1[AD8232 canal 1] -->|OUT GPIO34, LO GPIO32/33| E3[ESP32 Modo 3 V4]
  B2[AD8232 canal 2] -->|OUT GPIO35, LO GPIO25/27| E3
  E3 -->|GPIO23, 22, 21, 19, 18| S[5 servos, movimiento colectivo]
  X[Fuente externa de servos] --> S
  E3 -. USB/UART 115200 baud .-> D[Diagnóstico serie]
```

Los pines se transcriben del sketch V4. Las señales LO, la continuidad, el suministro de servos y el aislamiento requieren verificación en el hardware específico. La alimentación de servos no debe tomarse de la salida 3V3 del ESP32. GPIO0 no desconecta la fuente de los actuadores.
