# Arquitectura del sistema

El proyecto integra tres modos que comparten el contexto de una mano robótica experimental, pero no un flujo de control en tiempo real.

| Modo | Entrada | Procesamiento | Salida | Punto de entrada |
|---|---|---|---|---|
| 1 — adquisición | Dos salidas analógicas AD8232 | Firmware D3/V3 y aplicación OWO 3.2.0; herramientas de texto separadas para protocolos anteriores | CSV/JSON y visualización | `firmware/mode1/` y `software/mode1/` |
| 2 — análisis offline | CSV de `data/raw_csv/` | Filtros, características y entrenamiento exploratorio PyTorch | Tablas/figuras de `data/processed_results/` | `software/signal_processing/`, `software/machine_learning/` |
| 3 — control de mano | El firmware actualizado lee dos canales EMG; el sketch original no lee sensores | Umbrales y patrones calibrados en el firmware actualizado; ciclo temporizado en el original | Cinco señales colectivas de servo; LEDs solo en la variante actualizada | `firmware/mode3/` |

El Modo 1 no transmite datos al controlador de mano. El Modo 3 funciona de forma autónoma en la placa y no carga el clasificador PyTorch. No hay evidencia de una red neuronal entrenada conectada al hardware.

## Controladores Modo 3 activos

- `collective_open_close_original`: copia exacta del sketch original local. Hace un ciclo temporizado de cinco servos entre 0° y 180°; no lee EMG, LO ni botón, y no contiene calibración.
- `multigesture_led_controller`: único controlador Modo 3 basado en EMG. Clasifica dos canales, controla gestos colectivos y patrones calibrados de dedo medio/pulgar, y actualiza cinco indicadores GPIO. No lee LO.

El controlador multigesto comparte GPIO32/33/26 con los pines LO usados por la utilidad de diagnóstico Modo 1; son programas y cableados independientes. El sketch original de ciclo solo usa los pines de servo. Consulta `PINOUT.md` antes de cualquier conexión.

## Estructura del proyecto

- `firmware/`: sketches mantenidos, catálogo y compilación.
- `software/`: grabación, protocolos, procesamiento, modelos exploratorios y dependencias.
- `data/raw_csv/`: cinco CSV originales del paquete.
- `data/processed_results/`: destino de tablas, modelos y figuras derivados.
- `hardware/kicad/`: dos fuentes editables históricas; no representan la variante LED completa.
- `hardware/bom/`: inventario de componentes, cantidades conocidas y datos pendientes.
- `cad/stl/`: selección incompleta de 23 mallas y guías generales de impresión.
- `docs/`: procedimientos, evidencia y límites del estado publicado.
- `tools/`: compilación de manifiestos y pruebas de contratos de fuente.

No se incluyen registros privados de `contexto/`, manuscrito interno ni un esquema del Modo 1 o del controlador LED porque esos diseños eléctricos no se han verificado.
