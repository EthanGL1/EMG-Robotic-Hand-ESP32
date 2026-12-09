# Firmware ESP32

El árbol activo contiene el firmware D3/V3 de adquisición, dos utilidades Modo 1 con protocolos previos que aún tienen una función independiente y exactamente dos controladores Modo 3. Los modos Modo 3 son implementaciones distintas; no cargues uno suponiendo que usa el pinout del otro.

## Árbol

```text
firmware/
├── modo_1/
│   ├── emg_grabar_v3/                  # adquisición principal D3/V3
│   ├── emg_ad8232_diagnostic/          # lectura/diagnóstico serial con LO
│   └── emg_grabar_text_protocol/       # líneas numéricas para herramientas de protocolo anterior
├── modo_3/
│   ├── apertura_cierre_original/ # ciclo temporizado de servos, sin EMG
│   └── control_multigesto/    # controlador principal vigente del Modo 3
├── CATALOGO_DE_VERSIONES.md
└── compile_all.ps1
```

## Compilación

Requisitos: Arduino CLI, plataforma `esp32:esp32` y biblioteca `ESP32Servo` para los dos controladores Modo 3. Ejecuta desde la raíz del repositorio:

```powershell
arduino-cli core install esp32:esp32
arduino-cli lib install ESP32Servo
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
```

El script compila cinco sketches y no programa la placa. El objetivo `esp32:esp32:esp32` es una selección genérica de Espressif; no verifica que el módulo o la placa física coincidan.

## Selección del Modo 3

El controlador EMG actualizado `control_multigesto` es la implementación principal del Modo 3. Clasifica dos canales EMG y controla apertura/cierre colectivos, patrones de medio y pulgar y LEDs. `apertura_cierre_original` es la fuente local original seleccionada: recorre abierto 0°/cerrado 180° cada tres segundos y no lee EMG ni LO. No lo conectes a una mano montada hasta comprobar límites y topes mecánicos. Consulta [el pinout por sketch](../documentacion/ASIGNACION_DE_PINES.md), el [estado y límites actuales](../documentacion/LIMITACIONES.md) y las notas completas en cada `VERSION.md`.

El controlador multigesto espera 20 decisiones consecutivas de reposo antes de llamar a `Servo.attach()`. Es un interlock de software y no garantiza inmovilidad física ni desconecta la alimentación de servos.

No hay una red neuronal en los sketches activos. La clasificación se apoya en umbrales y patrones medidos en una calibración temporizada. Ninguna compilación confirma adquisición en placa, cableado, calidad de señal, potencia de servos, ángulos mecánicos o seguridad.
La hoja actual y el firmware usan cinco LED con ánodos en GPIO32/33/26/27/14 y cátodos a GND común; las salidas están activas en HIGH, conforme a la conexión reportada. Colores: verde reposo, azul puño, rojo abrir, blanco medio, amarillo pulgar. El tipo de LED y la limitación de corriente interna no se verificaron; no energices diodos desnudos en conexión directa.
