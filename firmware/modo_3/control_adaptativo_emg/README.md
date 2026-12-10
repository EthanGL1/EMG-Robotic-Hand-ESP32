# Controlador EMG adaptativo — candidato experimental

Este sketch es una alternativa experimental derivada del controlador del proyecto de referencia que el equipo proporcionó. El Modo 3 original de Ethan, `control_multigesto`, permanece intacto y sigue siendo la implementación vigente. Este candidato no se ha compilado en una placa, cargado ni probado con la mano física.

## Alcance del código

- Muestreo nominal de dos canales en ciclos de 1 ms; decisión cada 10 ms.
- Cadena digital con pasabanda 65–150 Hz, notch 60/120 Hz y envolvente RMS de 100 ms; MAV está disponible como alternativa.
- Calibración guiada por Monitor Serie con reposo, puño y extensión; normalización por canal y umbral adaptativo durante reposo.
- Modo de dos canales para abrir/cerrar y modo proporcional con un canal.
- Reposo sin órdenes, veto de cocontracción ambigua, antirrebote, refractario tras el puño y timeout de actividad.
- Parada de software por serie (`s`) y reanudación (`r`). Esta orden no corta la alimentación de los servos.
- Vigilancia por software de saturación, señal plana y atraso de muestreo. La vigilancia LO está desactivada por defecto.

Son propiedades del código y de pruebas sintéticas; no constituyen resultados de desempeño físico, seguridad eléctrica ni validación con personas.

## Pinout de entrada del sketch

| Función | GPIO | Nota |
|---|---:|---|
| AD8232 OUT flexor / extensor | 34 / 35 | Entrada ADC asumida por el sketch. |
| Servos pulgar, índice, medio, anular y meñique | 23, 22, 21, 19, 18 | Ángulos tomados del Modo 3 de Ethan, todavía por ajustar y verificar mecánicamente. |
| LO+ y LO− de los dos AD8232 | 32/33 y 25/26 | Deshabilitados por defecto. GPIO32, GPIO33 y GPIO26 están conectados a LED en el Modo 3 vigente; no activar LO sin cambiar y volver a verificar el cableado. |
| LED | Ninguno | Este candidato no conserva la interfaz de LED ni el inicio del Modo 3 multigesto. |

El sketch parte de la topología y pines del prototipo, pero el conflicto de LO/LED impide considerarlo compatible como sustituto listo para cargar. Actualiza el esquema y el [mapa de pines](../../../documentacion/ASIGNACION_DE_PINES.md) antes de habilitar LO o conectar hardware.

## Uso en banco, solo después de revisar hardware

1. Instala una versión compatible de `esp32:esp32` y `ESP32Servo`.
2. Revisa pinout, ángulos, fuente de servos, tierra, limitación de corriente, topes mecánicos y corte físico.
3. Compila; luego, en una prueba sin contacto humano, carga la placa y observa primero la calibración automática por Monitor Serie a 115200 baud.
4. Envía `m` para alternar modos, `s` para solicitar parada de software y `r` para reanudar. `c` reinicia calibración; `p` muestra sus valores y `g` alterna la salida compatible con Serial Plotter.
5. No consideres superado ningún ensayo físico hasta registrar el procedimiento, condiciones y resultados reales.

## Pruebas reproducibles

Desde la raíz del repositorio:

```bash
bash firmware/pruebas/control_adaptativo/run_tests.sh
```

El script compila y ejecuta 21 pruebas unitarias con señales sintéticas y 7 verificaciones del sketch con una implementación simulada de Arduino/ESP32. La simulación habilita la ruta de LO para verificar el comportamiento de esa rama de código; no demuestra que los pines físicos actuales sean compatibles. GitHub Actions repite estas pruebas y compila el sketch con las combinaciones fijadas del workflow.

## Procedencia y revisión

El usuario aportó el proyecto local de referencia y autorizó esta transferencia. El código de control ya figuraba en ese proyecto; esta rama cambia la ruta, adapta la orientación angular del pulgar a Ethan, elimina el botón como requisito y deja LO inactivo por defecto debido al conflicto de pines. La asistencia de IA empleada en el código previo y en esta adaptación se declara en [Uso de IA](../../../documentacion/USO_DE_IA.md). El equipo debe confirmar la autoría, entender el algoritmo, revisar el diff y aprobar su uso antes de incorporarlo a la demostración.
