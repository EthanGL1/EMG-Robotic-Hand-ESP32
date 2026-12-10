# Firmware ESP32

El árbol contiene el firmware D3/V3 de adquisición, utilidades Modo 1 de diagnóstico y captura serial, y tres implementaciones alternativas de Modo 3. No cargues un sketch suponiendo que usa el pinout de otro.

## Árbol

```text
firmware/
├── modo_1/
│   ├── emg_grabar_v3/                  # adquisición principal D3/V3
│   ├── emg_ad8232_diagnostic/          # lectura/diagnóstico serial con LO
│   └── emg_grabar_text_protocol/       # líneas numéricas de captura serial
├── modo_3/
│   ├── apertura_cierre_original/ # ciclo temporizado de servos, sin EMG
│   ├── control_multigesto/    # controlador principal vigente del Modo 3
│   └── control_adaptativo_emg/ # candidato experimental portado de la referencia
├── pruebas/control_adaptativo/ # pruebas C++ sintéticas y ESP32 simulado
├── FIRMWARE_ACTIVO.md
├── compile_all.ps1
└── compile_all.sh
```

## Compilación

Requisitos: Arduino CLI, plataforma `esp32:esp32` y biblioteca `ESP32Servo` para los controladores Modo 3. Ejecuta desde la raíz del repositorio:

```powershell
arduino-cli core install esp32:esp32
arduino-cli lib install ESP32Servo
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
```

En macOS/Linux también se puede ejecutar:

```bash
arduino-cli core install esp32:esp32
arduino-cli lib install ESP32Servo
bash firmware/compile_all.sh
```

Ambos scripts compilan los sketches encontrados bajo `firmware/` y no programan la placa. El objetivo `esp32:esp32:esp32` es una selección genérica de Espressif; no verifica que el módulo o la placa física coincidan. GitHub Actions compila los seis sketches con dos combinaciones fijadas del core ESP32 y ESP32Servo, y ejecuta pruebas sintéticas aisladas para el candidato. Esas combinaciones son una línea base de CI, no una afirmación sobre las versiones instaladas en el equipo físico.

## Selección del Modo 3

El controlador `control_multigesto` clasifica dos canales EMG y controla apertura/cierre colectivos, patrones de medio y pulgar y LEDs. `apertura_cierre_original` recorre abierto 0°/cerrado 180° cada tres segundos y no lee EMG ni LO. No lo conectes a una mano montada hasta comprobar límites y topes mecánicos. Consulta [el pinout por sketch](../documentacion/ASIGNACION_DE_PINES.md), las [limitaciones actuales](../documentacion/LIMITACIONES.md) y las notas de cada implementación.

`control_adaptativo_emg` es una tercera opción de Modo 3, separada y experimental: añade modo proporcional, umbral adaptativo y pruebas sintéticas; no conserva los LED ni el clasificador multigesto. Está adaptada al sentido angular del pulgar reportado por Ethan, pero no está probada en la mano. La monitorización LO está desactivada por defecto porque sus pines propuestos comparten GPIO con LED del montaje actual. Revisa su [ficha de uso y compatibilidad](modo_3/control_adaptativo_emg/README.md) antes de seleccionarla.

El controlador multigesto espera 20 decisiones consecutivas de reposo antes de llamar a `Servo.attach()`. Es un interlock de software y no garantiza inmovilidad física ni desconecta la alimentación de servos.

No hay una red neuronal en los sketches activos. La clasificación se apoya en umbrales y patrones medidos en una calibración temporizada. Ninguna compilación confirma adquisición en placa, cableado, calidad de señal, potencia de servos, ángulos mecánicos o seguridad.

Las pruebas del candidato se ejecutan con `bash firmware/pruebas/control_adaptativo/run_tests.sh`; usan señales sintéticas y un ESP32 simulado, no grabaciones ni hardware.
La hoja actual y el firmware usan cinco LED con ánodos en GPIO32/33/26/27/14 y cátodos a GND común; las salidas están activas en HIGH, conforme a la conexión reportada. Colores: verde reposo, azul puño, rojo abrir, blanco medio, amarillo pulgar. El tipo de LED y la limitación de corriente interna no se verificaron; no energices diodos desnudos en conexión directa.
