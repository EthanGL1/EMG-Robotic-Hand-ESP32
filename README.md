# Mano robótica con control sEMG y ESP32

Prototipo universitario de ingeniería para adquirir señales de electromiografía de superficie (sEMG), analizar registros de forma offline y accionar una mano mecánica. El repositorio contiene firmware ESP32, software Python, esquemáticos editables de KiCad y una selección de mallas STL.

El proyecto no es un dispositivo médico ni una prótesis validada. La configuración del código no demuestra que el hardware esté conectado, sea seguro o funcione físicamente.

## Modos de operación

| Modo | Función | Componentes principales |
|---|---|---|
| 1 | Adquisición de dos canales sEMG mediante protocolo D3/V3 | ESP32, dos canales AD8232 y OWO Python 3.2.0 |
| 2 | Inspección y análisis offline de CSV compatibles | Herramientas de procesamiento y modelo exploratorio PyTorch |
| 3 | Accionamiento de la mano | Un sketch original de ciclo colectivo o un controlador EMG multigesto; son firmwares alternativos |

El Modo 1 no controla los servos en tiempo real. El Modo 2 no se carga en el ESP32. Los dos sketches del Modo 3 usan conexiones distintas; consulta el [mapa de pines](documentacion/ASIGNACION_DE_PINES.md) antes de cablear.

## Estructura

```text
firmware/       Programas Arduino activos e implementaciones mantenidas
software/       Adquisición, protocolos, análisis y dependencias
electronica/       KiCad y lista de materiales
diseno_3d/        Inventario de 23 mallas y guías de impresión
datos/datos_originales/   Cinco CSV publicados; nuevas capturas ignoradas por Git
datos/resultados/  Resultados procesados locales
documentacion/           Arquitectura, instalación, uso, límites y referencias
herramientas/          Generador de manifiestos y utilidades de mantenimiento
```

## Inicio rápido

Consulta la [guía de uso](documentacion/GUIA_DE_USO.md) para preparar los entornos de Python en Windows, seleccionar un puerto serial y ejecutar las aplicaciones. El firmware activo y sus limitaciones se describen en [firmware/](firmware/README.md). Las dependencias están separadas por entorno en `software/dependencias/`.

## Datos experimentales

Cinco registros sEMG originales están publicados en [`datos/datos_originales/`](datos/datos_originales/). Las nuevas capturas permanecen locales e ignoradas por Git. La autorización de distribución fue declarada por el propietario del repositorio; el inventario, los esquemas y la procedencia se describen en [datos y modelos](documentacion/DATOS_Y_MODELOS.md).

## Materiales y costos

Consulta la [lista independiente de materiales y costos](electronica/materiales_y_costos/LISTA_DE_MATERIALES_Y_COSTOS.md).

## Hardware y fabricación

El proyecto KiCad vigente se encuentra en `electronica/kicad/control_multigesto/`; el [esquemático editable y su PDF](electronica/kicad/README.md) documentan el controlador multigesto. El inventario CAD contiene 23 mallas, no un kit completo validado. Sigue la [guía general de impresión FDM](diseno_3d/GUIA_DE_IMPRESION.md) y confirma escala, ajuste y recorrido de tendones en un montaje sin energía.

Los LEDs están documentados con ánodos a GPIO y cátodos a tierra común, pero no se confirmó la limitación de corriente. La alimentación de servos tampoco está especificada. No energices LEDs sin limitación adecuada ni alimentes servos desde la línea lógica del ESP32.

## Seguridad, alcance y licencias

Mantén disponible un medio físico para desconectar la alimentación de los actuadores. No conectes electrodos a una persona para validar software. La adquisición, el movimiento, el circuito, el ajuste mecánico y la seguridad requieren evaluación independiente en el hardware real.

Las mallas derivadas de InMoov conservan su atribución y licencia específica. Esa licencia no cubre automáticamente firmware, software, datos, esquemáticos ni documentación; revisa [avisos de terceros](documentacion/LICENCIAS_Y_ATRIBUCIONES.md).
