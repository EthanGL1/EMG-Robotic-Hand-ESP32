# Arquitectura del sistema y modos de software

El proyecto integra adquisición sEMG, análisis offline y control autónomo de una mano experimental. El Modo 1 no transmite señales al controlador de mano en tiempo real; el Modo 3 no carga el modelo PyTorch.

## Modos y protocolos

| Modo | Entrada y procesamiento | Salida | Fuentes mantenidas |
|---|---|---|---|
| 1 — adquisición D3/V3 | Dos salidas analógicas AD8232; firmware D3/V3 y OWO 3.2.0. GPIO34/35 y 921600 baud son configuración de código. El objetivo de 1 kHz no es una tasa física medida. OWO enumera puertos y deja seleccionar el COM en tiempo de ejecución. | Visualización y archivos CSV/JSON en `datos/datos_originales/`; sin control de servos. | `firmware/modo_1/emg_grabar_v3/`, `software/modo_1/OWO.py` |
| 1 — adquisición y diagnóstico serial | El firmware de texto numérico y `grabar_emg_v2.py` usan 921600 baud; el diagnóstico AD8232 lee OUT/LO a 115200 baud. No mezclar framing, baud ni firmware con D3/V3. | Captura o diagnóstico serial, separados de OWO D3/V3. | `firmware/modo_1/emg_grabar_text_protocol/`, `software/adquisicion/grabar_emg_v2.py`, `firmware/modo_1/emg_ad8232_diagnostic/` |
| 2 — análisis offline | `modelo_emg_torch.py` lee CSV con `etiqueta`/`repeticion` y `mV`, o `flexores_mV`/`extensores_mV`; rechaza directamente el esquema D3/V3. Extrae rasgos por repetición y usa validación cruzada estratificada aleatoria. El preflight exige al menos cuatro repeticiones válidas por clase para cuatro pliegues y que cada ID de repetición corresponda a una sola etiqueta. | Tablas, figuras y modelo experimental local en `datos/resultados/`; no se publica modelo entrenado ni se conecta a firmware. | `software/procesamiento_senales/`, `software/aprendizaje_automatico/modelo_emg_torch.py` |
| 3 — ciclo colectivo | No lee EMG ni LO; rutina temporizada de cinco servos, entre 0° y 180° con pausas de 3 s. | Movimiento colectivo de ensayo, sin calibración ni gestos independientes. | `firmware/modo_3/apertura_cierre_original/` |
| 3 — controlador multigesto | Lee dos canales EMG en GPIO34/35, sin usar LO. Clasifica con umbrales y patrones calibrados, no con red neuronal. | Apertura/cierre colectivos y patrones calibrados para medio/pulgar; cinco indicadores de estado. | `firmware/modo_3/control_multigesto/` |
| 3 — control adaptativo experimental | Lee GPIO34/35, usa RMS/MAV, normalización y umbral adaptativo; ofrece dos canales y un modo proporcional. Incluye parada por software. | Apertura/cierre o posición proporcional para cinco servos; no usa LED. LO está desactivado por defecto por conflicto de GPIO con el montaje actual. | `firmware/modo_3/control_adaptativo_emg/` |

Las utilidades de texto `software/protocolos_experimentales/grabar_abrir_cerrar.py` y `owo_multimovement_gui.py` ejecutan flujos seriales independientes. `software/procesamiento_senales/revisar_calidad.py` recibe registros de esos protocolos y no reemplaza OWO 3.2.0/D3/V3.

El análisis offline usa una fila de características por repetición. Las repeticiones de una persona o sesión pueden caer en particiones distintas; las métricas no prueban generalización entre sujetos o sesiones. El filtrado bidireccional se aplica dentro de cada segmento movimiento/reposo de una repetición.

## Diagrama del sistema

~~~mermaid
flowchart LR
  flexor[AD8232 flexores] -->|OUT GPIO34| acquisition[ESP32 Modo 1 D3/V3]
  extensor[AD8232 extensores] -->|OUT GPIO35| acquisition
  acquisition -->|USB UART 921600 baud| owo[OWO Python 3.2.0]
  owo --> raw[CSV local]
  raw --> offline[Análisis offline]
  offline --> processed[Resultados locales]

  channel_a[Canal EMG A] -->|OUT GPIO34| hand[ESP32 controlador EMG Modo 3]
  channel_b[Canal EMG B] -->|OUT GPIO35| hand
  hand -->|GPIO23 22 21 19 18| servo[Cinco servos]
  hand -->|GPIO32 33 26 27 14| indicators[LED de estado]
  cycle[Sketch original temporizado, sin EMG] -->|GPIO23 22 21 19 18| servo
  adaptive["Control adaptativo experimental (sin validación física)"] -->|GPIO23 22 21 19 18| servo
  supply[Fuente separada para servos] --> servo
~~~

## Control Modo 3 y límites

Los tres sketches Modo 3 son alternativas y no se cargan simultáneamente. El controlador multigesto espera 20 decisiones consecutivas de reposo antes de `Servo.attach()`. Sus LED se reportan activos en HIGH, con ánodos a GPIO32/33/26/27/14 y cátodos a GND común; el tipo de diodo y la limitación de corriente no están confirmados. El candidato adaptativo no incluye LEDs y propone LO en pines conectados a LED, por lo que esa detección permanece desactivada. Mantén una fuente de servos separada y un medio físico para desconectar su alimentación. Revisa topes y movimiento sin carga antes de cualquier ensayo.

GPIO32/33 también aparecen como LO en la utilidad de diagnóstico Modo 1; esa herramienta y el Modo 3 corresponden a programas y conexiones independientes. Consulta [ASIGNACION_DE_PINES.md](ASIGNACION_DE_PINES.md) antes de cablear.

## Organización

- `firmware/`: sketches activos, descripciones de implementaciones y compilación.
- `software/`: adquisición, protocolos, análisis y dependencias separadas.
- `datos/datos_originales/`: contiene cinco registros sEMG originales; `datos/muestras_equilibradas/` contiene 24 submuestras derivadas y sus manifiestos. El propietario confirmó la autorización de distribución pública; las nuevas capturas siguen ignoradas por Git. Consulta `PRIVACIDAD_Y_DATOS.md`.
- `datos/resultados/`: destino local de datos derivados.
- `electronica/kicad/`: el proyecto editable vigente del Modo 3.
- `electronica/materiales_y_costos/`: componentes, materiales, cantidades conocidas y datos pendientes.
- `diseno_3d/`: selección incompleta de 23 mallas y guías FDM generales.
- `documentacion/`: arquitectura, instrucciones de uso y límites técnicos.
- `herramientas/`: generación de manifiestos y utilidades de mantenimiento.

No hay esquemáticos dedicados al grabador D3/V3 ni al ciclo original de servos; sus pinouts se describen desde el firmware.
