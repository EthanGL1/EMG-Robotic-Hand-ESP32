# EMG Robotic Hand ESP32

Repositorio de ingeniería para una mano robótica experimental controlada con sEMG. Incluye firmware ESP32/Arduino versionado, software de adquisición y análisis en Python, esquemáticos KiCad, mallas STL seleccionadas, grabaciones CSV y guías de uso.

El sistema no es un dispositivo médico ni una prótesis validada. Las tablas de pines describen cada sketch; no sustituyen la comprobación de continuidad, alimentación, aislamiento y límites eléctricos del hardware real.

## Estructura del repositorio

```text
firmware/
  mode1/                         Adquisición D3/V3
  mode3/                         Control colectivo V1–V5
  legacy_candidates/             Sketches Windows conservados como variantes
  CATALOGO_VERSIONES.md
  compile_all.ps1
reference_originals/
  windows_source_2026-12-08/     Copias originales de scripts, notas y sketches
hardware/
  kicad/                         Fuentes editables .kicad_sch/.kicad_pro
  bom/                           Lista de componentes y materiales
cad/
  stl/                           23 mallas STL seleccionadas y guías de impresión
software/
  mode1/                         OWO 3.2.0 y grabador EMG v3
  legacy_windows/                Scripts de adquisición/análisis Windows
  requirements.txt               Dependencias fijadas para las herramientas legacy
data/
  raw_csv/                       Cinco grabaciones sEMG de origen
  processed_results/             Destino documentado de resultados procesados
docs/
  diagrams/                      Arquitectura técnica en Mermaid
  ...                            Pinout, montaje, seguridad y reproducibilidad
tools/
  build_release_manifests.py
  tests/
```

`reference_originals/windows_source_2026-12-08/` conserva una copia sin editar del código y las notas entregadas en la carpeta fuente. Las grabaciones originales se encuentran una sola vez en `data/raw_csv/`. No se encontró un modelo CAD paramétrico, STEP, perfil de laminado específico de impresora ni G-code.

## Modos de operación

| Modo | Firmware | Función | Enlace serie | Software |
|---|---|---|---|---|
| Modo 1 | D3/V3 | Adquiere dos canales sEMG; no mueve servos | USB/UART, 921600 baud | `software/mode1/OWO.py` |
| Modo 3 | V1–V5 | Umbrales EMG y apertura/cierre colectivos con cinco señales de servo | USB/UART, 115200 baud | Monitor serie para diagnóstico |
| Legacy Windows | Sketches dentro de `firmware/legacy_candidates/` | Variantes históricas de adquisición, un servo, cinco servos o LEDs | 115200 o 921600 baud según sketch | Scripts en `software/legacy_windows/` |

Modo 1 y Modo 3 son configuraciones distintas. Los archivos legacy se incluyen para conservar y documentar las variantes de la fuente; no se intercambian automáticamente con D3/V3 o V4.

## Tabla de conexiones por versión

Las asignaciones corresponden al código fuente de cada sketch. Confirma el modelo exacto de ESP32 y las etiquetas de los breakout AD8232 antes de cablear.

| Versión | AD8232 OUT | LO+ canal 1/2 | LO− canal 1/2 | Señales de servo | BOOT | Serie |
|---|---|---|---|---|---|---|
| Modo 1 D3/V3 | Flexores GPIO34; extensores GPIO35 | No leídos | No leídos | Ninguna | — | 921600 |
| Modo 3 V1 (dos copias) | GPIO34 / GPIO35 | GPIO32 / GPIO25 | GPIO33 / GPIO26 | Pulgar 23, índice 22, medio 21, anular 19, meñique 18 | GPIO0 | 115200 |
| Modo 3 V2, V3, V4 y V5 | GPIO34 / GPIO35 | GPIO32 / GPIO25 | GPIO33 / GPIO27 | Pulgar 23, índice 22, medio 21, anular 19, meñique 18 | GPIO0 | 115200 |
| Legacy `emg_grabar` | GPIO34 / GPIO35 | No leídos | No leídos | Ninguna | — | 921600, línea CSV de 3 columnas |
| Legacy `emg_ad8232` | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | Ninguna | — | 115200 |
| Legacy `mano_emg_1servo` | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | Un servo en GPIO23 | GPIO0 | 115200 |
| Legacy `mano_emg_servos` | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | Pulgar 22, índice 27, medio 26, anular 25, meñique 21 | GPIO0 | 115200 |
| Legacy `Mano_EMG_Original_LEDS` | GPIO34 / GPIO35 | No leídos | No leídos | Pulgar 23, índice 22, medio 21, anular 19, meñique 18 | GPIO0 | 115200; LEDs 32, 33, 26, 27 y 14 |

En los modos con servos, las salidas están controladas colectivamente; no representan dedos independientemente controlados. GPIO0 desconecta/activa señales PWM según el firmware, pero no corta la alimentación de los actuadores ni es un paro de emergencia eléctrico.

## Instalación y ejecución en Windows

### Modo 1: OWO D3/V3

El entorno versionado de este modo usa Python 3.15.2 y dependencias fijadas en `software/mode1/requirements-mode1.txt`.

```powershell
py -3.15 -m venv .venv-mode1
.\.venv-mode1\Scripts\Activate.ps1
python -m pip install -r software\mode1\requirements-mode1.txt
python software\mode1\OWO.py --version
python software\mode1\OWO.py --help
python software\mode1\OWO.py --list-ports
```

Carga el sketch D3/V3 correspondiente. Cierra Arduino Serial Monitor y cualquier aplicación que tenga abierto el mismo puerto antes de iniciar la adquisición. La detección de puertos no fija un COM concreto.

### Herramientas legacy de Windows

Los scripts originales indicaban Python 3.12 de 64 bits. `software/requirements.txt` fija las dependencias de adquisición y análisis de esas herramientas.

```powershell
py -3.12 -m venv .venv-legacy
.\.venv-legacy\Scripts\Activate.ps1
python -m pip install -r software\requirements.txt
python software\legacy_windows\OWO_legacy.py
python software\legacy_windows\grabar_emg_v2.py
python software\legacy_windows\grabar_abrir_cerrar.py
python software\legacy_windows\modelo_emg_torch.py data\raw_csv\emg_dual_20261124_174114.csv
```

El software puede enumerar los adaptadores disponibles. Selecciona el puerto real que muestre Windows; cierra el monitor serie antes de grabar. Los modos de adquisición legacy producen el protocolo de línea de su sketch y no el framing D3/V3 con CRC.

### Compilar firmware

Con Arduino CLI, el core ESP32 y ESP32Servo instalados, desde PowerShell en la raíz:

```powershell
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
```

El script compila las siete versiones de la línea principal. No carga firmware a la placa. Los candidatos legacy se compilan por separado y no se incluyen en ese comando.

## Datos

`data/raw_csv/` contiene las cinco grabaciones de origen con las columnas y etiquetas originales. `data/processed_results/` es el destino para salidas derivadas; no se añadieron resultados calculados que no estuvieran disponibles en la carpeta fuente. Consulta `data/raw_csv/README.md` y `docs/DATA_AND_MODELS.md` para el esquema.

## Hardware y seguridad

- Los módulos AD8232 y el ESP32 deben conectarse según la hoja de datos del módulo y la placa exactos. El uso de 3.3 V y tierra común está descrito como configuración de referencia; verifica cada breakout.
- Alimenta los servos desde una fuente separada dimensionada para los actuadores y conecta las tierras según el diseño verificado. No alimentes servos desde el pin 3V3 del ESP32.
- Retira la alimentación del actuador antes de ajustar tendones o partes mecánicas. GPIO0 no es un corte de potencia.
- No conectes electrodos a una persona ni uses la mano como dispositivo clínico basándote solo en este repositorio.
- Las 23 mallas STL son una selección incompleta; no se ha validado ajuste, holgura, recorrido de tendones o montaje completo.

Consulta [docs/PINOUT.md](docs/PINOUT.md), [docs/KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md), [cad/stl/PRINTING_GUIDE.md](cad/stl/PRINTING_GUIDE.md) y [hardware/bom/README.md](hardware/bom/README.md) antes de preparar el montaje.

## Atribución y licencias

Las mallas derivadas de InMoov se atribuyen a Gaël Langevin / InMoov bajo CC BY-NC 3.0, con el alcance descrito en [cad/stl/README.md](cad/stl/README.md) y [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md). Esa licencia no se extiende automáticamente al firmware, software, esquemáticos, datos ni documentación del proyecto.
