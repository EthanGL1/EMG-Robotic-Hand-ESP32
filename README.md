# Mano robótica EMG con ESP32

[![Quality checks](https://github.com/EthanGL1/EMG-Robotic-Hand-ESP32/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/EthanGL1/EMG-Robotic-Hand-ESP32/actions/workflows/quality.yml?query=branch%3Amain)

Prototipo universitario para capturar señales de electromiografía superficial (sEMG), analizarlas offline y controlar una mano mecánica mediante ESP32. Este repositorio conserva firmware, software Python, 24 submuestras sEMG equilibradas, una selección de 23 mallas STL, un proyecto KiCad y documentación de métodos y límites.

> **Alcance:** no es un dispositivo médico ni una prótesis validada. Tener código, esquemas o STL no demuestra que el montaje esté cableado, sea seguro o funcione físicamente.

> **Datos humanos:** el propietario confirmó que cuenta con autorización para publicar las 24 submuestras equilibradas. El cruce de procedencia con el repositorio fuente asigna 12 muestras al participante seudonimizado P01 (R01–R03, M01–M12) y 12 a P02 (R04–R06, M13–M24). Son muestras de dos participantes, no 24 pacientes ni 24 sujetos independientes. No se publican documentos personales ni se afirma aprobación ética. Consulta [Privacidad y datos](documentacion/PRIVACIDAD_Y_DATOS.md) y [la guía del conjunto equilibrado](datos/muestras_equilibradas/README.md).

## Cómo se relacionan los modos

| Modo | Función | Resultado | Límite clave |
|---|---|---|---|
| 1. Captura | El ESP32 transmite dos canales sEMG por el protocolo D3/V3; Python/OWO recibe la sesión. | Visualización y archivos CSV/JSON. | No acciona servos en tiempo real. |
| 2. Análisis offline | Procesamiento de CSV compatibles y clasificación exploratoria con PyTorch. | Métricas, figuras y modelo local. | No se despliega en el ESP32; la validación aleatoria por repetición no prueba generalización entre personas o sesiones. |
| 3. Control | Control multigesto vigente, un ciclo temporizado y un candidato experimental adaptativo. | Órdenes a cinco servos y LED en el controlador vigente. | El ciclo no lee EMG; ni el control vigente ni el candidato usan el modelo PyTorch. El candidato aún no se validó en hardware. |

```mermaid
flowchart LR
    accTitle: Arquitectura del prototipo EMG
    accDescr: La captura produce CSV para análisis offline. Una ruta independiente lleva dos canales EMG al controlador multigesto vigente, que envía órdenes a servos y LED. Un ciclo temporizado y un controlador adaptativo experimental son alternativas separadas.
    emg_a[AD8232 A] -->|GPIO34| capture[ESP32 de captura]
    emg_b[AD8232 B] -->|GPIO35| capture
    capture -->|UART D3/V3| python[OWO y Python]
    python --> csv[CSV local]
    csv --> analysis[Modelo offline]
    emg_a -->|GPIO34| hand[Control EMG ESP32]
    emg_b -->|GPIO35| hand
    hand --> servos[Cinco servos]
    hand --> leds[Cinco LED]
    cycle[Sketch alternativo temporizado] --> servos
    adaptive["Control adaptativo experimental (sin validación física)"] --> servos
```

El diagrama técnico con pinout, formatos y dependencias está en [Arquitectura](documentacion/ARQUITECTURA.md). El esquema Modo 3 está en [KiCad](electronica/kicad/README.md).

El [controlador adaptativo experimental](firmware/modo_3/control_adaptativo_emg/README.md) y sus [pruebas sintéticas](firmware/pruebas/control_adaptativo/run_tests.sh) se añadieron como alternativa revisable. No sustituye el firmware multigesto de Ethan; su detección LO está desactivada por defecto porque hay pines compartidos con los LED del cableado vigente.

## Ejecución y comprobaciones

Consulta la [guía de uso](documentacion/GUIA_DE_USO.md) y [reproducibilidad](documentacion/REPRODUCIBILIDAD.md) para entornos, captura y análisis. Desde la raíz, con el entorno Python de análisis instalado:

```bash
python -m unittest discover -s herramientas/pruebas -v
python -m unittest discover -s software/aprendizaje_automatico/pruebas -v
python -m unittest discover -s software/modo_1/grabacion_emg_v3/pruebas -v
python herramientas/build_release_manifests.py --check
```

Para compilar los sketches con Arduino CLI:

```bash
bash firmware/compile_all.sh
```

GitHub Actions ejecuta las pruebas, valida manifiestos y hashes y compila los sketches con dos combinaciones fijadas del core ESP32 y `ESP32Servo`. CI no lee los CSV humanos ni publica métricas de clasificación. La compilación no verifica placa, conexión, carga, seguridad o movimiento real. Consulta el [reporte técnico](REPORTE.md) para resultados y pendientes.

## Fabricación y análisis biomecánico

La carpeta [diseño 3D](diseno_3d/README.md) contiene 23 mallas, una guía FDM y el [inventario visual](diseno_3d/mano_derecha/documentacion/Inventario_visual_STL.png). El inventario representa archivos CAD; no es una fotografía del prototipo impreso o ensamblado.

El [análisis biomecánico](documentacion/ANALISIS_BIOMECANICO.md) separa longitudes reportadas y geometría de los STL de cálculos condicionales. Los grados de libertad, el recorrido articular, los brazos de momento efectivos, la tensión y la fuerza de prensión todavía requieren mediciones en el conjunto real.

## Datos, seguridad y atribución

El [índice de datos](documentacion/DATOS_Y_MODELOS.md) describe las 24 submuestras equilibradas disponibles. Cada CSV contiene 98.000 filas y 14 ensayos. La asignación se verifica por la carpeta de participante del repositorio fuente y el cruce de los seis registros de origen: R01–R03 corresponden a P01 y R04–R06 a P02. Las capturas completas y los 18 bloques archivados no forman parte de este paquete. Las capturas locales y resultados permanecen fuera de Git; publica otros datos únicamente con permisos y procedencia documentados.

Antes de energizar: revisa el [mapa de pines](documentacion/ASIGNACION_DE_PINES.md), los [límites técnicos](documentacion/LIMITACIONES.md), la alimentación real de los servos y la limitación de corriente de los LED. Debe existir un medio físico para desconectar la alimentación de actuadores. No conectes electrodos a una persona para validar solo software.

Las mallas derivadas de InMoov conservan atribución y licencia acotada a esos archivos. El repositorio no tiene una licencia general para su código, datos, documentación o esquemas; consulta [licencias y atribuciones](documentacion/LICENCIAS_Y_ATRIBUCIONES.md) antes de redistribuirlos.

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| firmware/ | Sketches ESP32 activos, variantes de control y sus instrucciones. |
| software/ | Adquisición, protocolos seriales, procesamiento y análisis offline. |
| datos/muestras_equilibradas/ | Los 24 CSV publicados, sus instrucciones y manifiestos. |
| datos/datos_originales/ | Destino local de capturas originales; los CSV se excluyen de Git. |
| datos/resultados/ | Destino local de resultados derivados; se excluyen de Git. |
| electronica/ | Proyecto KiCad y lista de materiales. |
| diseno_3d/ | Mallas STL, inventario y guía de impresión. |
| documentacion/ | Arquitectura, métodos, datos, privacidad, límites y referencias. |
| herramientas/ | Manifiestos de publicación y scripts de mantenimiento. |

## Documentos

| Documento | Contenido |
|---|---|
| [REPORTE.md](REPORTE.md) | Informe del sistema, datos, método, mecánica, pruebas y limitaciones. |
| [Trazabilidad de rúbrica](documentacion/TRAZABILIDAD_RUBRICA.md) | Evidencia por criterio; pesos provisionales pendientes de confirmar contra el PDF oficial. |
| [Análisis biomecánico](documentacion/ANALISIS_BIOMECANICO.md) | Geometría, ecuaciones condicionales y mediciones pendientes. |
| [Comparación y transferencia](documentacion/COMPARACION_Y_TRANSFERENCIA.md) | Qué se conservó y qué se tomó del repositorio de referencia. |
| [Índice de documentación](documentacion/README.md) | Arquitectura, uso, datos, electrónica, licencias y protocolos. |
| [Registro de asistencia de IA](documentacion/USO_DE_IA.md) | Cambios asistidos y revisión humana pendiente. |
