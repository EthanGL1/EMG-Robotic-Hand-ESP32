# Mano robótica EMG — ESP32

Proyecto de ingeniería experimental para adquisición de sEMG con AD8232 y control colectivo de una mano robótica con ESP32. El repositorio reúne firmware, adquisición y análisis Python, esquemáticos KiCad editables, mallas STL seleccionadas, cinco CSV originales y documentación de uso y trazabilidad.

No es un dispositivo médico, una prótesis validada ni una certificación de seguridad. Los pines y parámetros describen los archivos de código; el cableado, las características eléctricas y el comportamiento físico requieren validación en el equipo real.

## Estado vigente

| Parte | Implementación mantenida | Estado de esta entrega |
|---|---|---|
| Modo 1 — adquisición | ESP32 D3/V3 y OWO Python 3.2.0 | Pruebas offline y comandos de diagnóstico; adquisición física no verificada en este cierre |
| Modo 1 — herramientas auxiliares | Sketch de diagnóstico AD8232, sketch de protocolo de texto, scripts de calidad y adquisición | Conservados por función; no sustituyen D3/V3 |
| Modo 3 — ciclo original de servos | Abre y cierra cinco servos en secuencia temporizada, sin entrada EMG | Copia exacta de la fuente local, verificada por SHA-256; compilación sin prueba física |
| Modo 3 — controlador EMG actualizado | Control multigesto con LEDs, derivado del sketch incluido en Mano_EMG_Original_LEDS.zip | Interlock de reposo, estado de LED y calibración manual corregidos con regresiones; sin carga ni ensayo físico |
| Datos | Cinco CSV de origen en data/raw_csv/ | Archivos preservados sin cambios; no se añadieron capturas nuevas |
| Hardware | Dos hojas KiCad heredadas y BOM revisada | No existe hoja para D3/V3 ni para el controlador LED; ERC no sustituye el chequeo físico |
| Mecánica | 23 mallas STL seleccionadas | Conjunto incompleto; sin impresión ni validación de ensamble |

## Arquitectura

~~~mermaid
flowchart LR
  flexor[AD8232 flexores] -->|GPIO34| mode1[ESP32 D3/V3]
  extensor[AD8232 extensores] -->|GPIO35| mode1
  mode1 -->|USB UART 921600 baud| owo[OWO Python 3.2.0]
  owo --> raw[data/raw_csv]
  raw --> analysis[Procesamiento offline]
  analysis --> results[data/processed_results]

  emg_a[Canal EMG A] -->|GPIO34| hand[ESP32 controlador EMG Modo 3]
  emg_b[Canal EMG B] -->|GPIO35| hand
  hand -->|PWM GPIO23 22 21 19 18| servos[Cinco servos colectivos]
  hand -->|LED GPIO32 33 26 27 14| leds[Indicadores de estado]
  cycle[Sketch original de ciclo] -->|PWM GPIO23 22 21 19 18| servos
  supply[Fuente de servos separada] --> servos
~~~

La adquisición Modo 1 no controla la mano en tiempo real. Los dos controladores Modo 3 son firmware independientes y no se cargan simultáneamente. Consulta [arquitectura](docs/ARCHITECTURE.md), [pinout](docs/PINOUT.md) y [modos de software](docs/SOFTWARE_MODES.md).

## Estructura

~~~text
firmware/
  mode1/                         D3/V3 y sketches auxiliares de diagnóstico/protocolo
  mode3/
    collective_open_close_original/
    multigesture_led_controller/
software/
  mode1/                         OWO 3.2.0, diagnóstico y pruebas
  acquisition/                   Grabadores seriales auxiliares
  experimental_protocols/        Protocolos experimentales y visualización
  signal_processing/             Evaluación de calidad
  machine_learning/              Entrenamiento y evaluación offline
  requirements/                  Dependencias separadas por entorno
hardware/
  kicad/                         Fuentes editables disponibles
  bom/                           Electrónica, materiales y datos desconocidos
cad/stl/                          Inventario mecánico seleccionado
data/
  raw_csv/                        Cinco CSV originales
  processed_results/              Destino de resultados derivados
docs/
  diagrams/                       Arquitectura Mermaid
  checkpoints/                    Registro verificable de publicación
tools/
  tests/                           Pruebas de rutas, manifiestos y firmware
~~~

Las versiones retiradas del Modo 3 se pueden recuperar del historial Git. No se mantienen carpetas legacy, archive o copias espejo de los archivos fuente en el árbol activo.

## Firmware mantenido y conexiones

| Implementación | EMG | LO | Servos / LEDs | Serial |
|---|---|---|---|---:|
| Modo 1 D3/V3 | flexores GPIO34; extensores GPIO35 | no leído | sin servos | 921600 baud |
| Modo 3 original: ciclo de servos | no lee EMG | no lee LO | servos GPIO23/22/21/19/18; alterna 0°/180° con pausas de 3 s | 115200 baud |
| Modo 3 actualizado: control EMG multigesto | OUT GPIO34/35 | no leído | servos GPIO23/22/21/19/18; LEDs GPIO32/33/26/27/14 | 115200 baud |

El controlador EMG multigesto acepta modos internos 2, 3 y 4 por serial. Son configuraciones internas de ese sketch, no los modos generales de software del repositorio. Distingue puño, apertura y patrones calibrados de dedo medio/pulgar mediante umbrales y comparación con plantillas; no usa una red neuronal. El sketch original solo prueba un ciclo de servo y no procesa EMG. Revisa los VERSION.md de firmware/mode3 para parámetros, comandos, algoritmos y hashes.

El pin BOOT/GPIO0 no es un paro de emergencia. Servo.detach() detiene PWM, no la alimentación eléctrica de los servos. Usa una fuente de actuadores adecuada y retira su energía antes de ajustar la mecánica.

## Instalación y ejecución en Windows

Usa un entorno independiente para el grabador Modo 1:

~~~powershell
py -3.15 -m venv .venv-mode1
.\.venv-mode1\Scripts\Activate.ps1
python -m pip install -r software\requirements\mode1.txt
python software\mode1\doctor.py
python software\mode1\OWO.py --version
python software\mode1\OWO.py --help
python software\mode1\OWO.py --list-ports
~~~

Carga firmware/mode1/emg_grabar_v3/emg_grabar_v3.ino en la placa correspondiente. Cierra el monitor serie antes de abrir el puerto desde OWO. La detección de puertos enumera adaptadores; el puerto se elige en ejecución.

Para compilar los cinco sketches mantenidos, instala Arduino CLI, el core Espressif ESP32 y ESP32Servo y ejecuta desde PowerShell:

~~~powershell
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
~~~

La compilación no programa la placa. Ejecuta las suites offline con:

~~~powershell
python -B -m unittest discover -s software/mode1/grabacion_emg_v3/tests -p test_grabador_emg_v3.py -v
python -B -m unittest discover -s tools/tests -p "test_*.py" -v
~~~

Las herramientas de investigación tienen dependencias separadas en software/requirements/legacy-research.txt; consulta software/README.md antes de ejecutar el modelo.

## Datos y reproducibilidad

Los cinco CSV en data/raw_csv/ conservan bytes originales y hashes documentados en data/raw_csv/README.md. Las nuevas capturas se mantienen ignoradas por Git; configura su salida en software/project_paths.py si necesitas conservarlas localmente. Los resultados derivados se guardan en data/processed_results/.

El modelo PyTorch es una herramienta offline heredada. Sus particiones por filas pueden mezclar muestras de una sesión entre entrenamiento y validación; no uses esas métricas para afirmar generalización entre sesiones o participantes. No hay modelo conectado al firmware ni resultados nuevos entrenados en esta consolidación.

Regenera docs/PUBLIC_RELEASE_MANIFEST.csv y SHA256SUMS.txt después de preparar los archivos en el índice:

~~~powershell
python tools/build_release_manifests.py
~~~

Revisa [reproducibilidad](docs/REPRODUCIBILITY.md), [estado científico](docs/SCIENTIFIC_STATUS.md), [limitaciones](docs/KNOWN_ISSUES.md) y el último checkpoint en docs/checkpoints/.

## Electrónica y mecánica

Las fuentes KiCad disponibles son hojas de referencia del controlador original. No representan las tres configuraciones requeridas: no hay hoja del sistema D3/V3 ni del controlador LED. La BOM marca componentes y valores no verificados como desconocidos; en particular, aún deben definirse LEDs, resistencias limitadoras, conectores, alimentación y cableado.

cad/stl/ contiene 23 mallas seleccionadas, no un kit completo validado. No se suministran CAD paramétrico, STEP, escala confirmada, perfil de laminado específico ni G-code. Selecciona los ajustes a partir de la impresora y el filamento reales, revisa cada pieza en el laminador y comprueba ajuste y tendones en un banco sin energía antes de montar.

## Seguridad, licencia y procedencia

No conectes electrodos a una persona ni uses la mano en una persona basándote únicamente en este repositorio. No se verificaron aislamiento, seguridad eléctrica, corriente de electrodo, movimiento, fuerza, repetibilidad ni latencia física.

Las mallas derivadas de InMoov llevan la atribución y el aviso CC BY-NC 3.0 descritos en [cad/stl/README.md](cad/stl/README.md) y [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md). Esa atribución no concede licencia general para el firmware, Python, KiCad, datos o documentos y no implica aprobación de InMoov.
