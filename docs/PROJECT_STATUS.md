# Estado del proyecto

**Corte documental:** 8 de diciembre de 2026. La rama activa de publicación es `chore/repository-reconciliation-20261208`; el historial del PR conserva las versiones retiradas.

## Implementaciones vigentes

| Área | Estado |
|---|---|
| Modo 1 adquisición | OWO Python 3.2.0 con firmware D3/V3, dos canales, protocolo D3, CRC y salida CSV/JSON. Frecuencia de 1 kHz y baud 921600 son objetivos configurados, no medidas físicas. |
| Modo 1 apoyo | Firmware de diagnóstico AD8232/LO y firmware de protocolo numérico 921600; se conservan por su protocolo y función de depuración distintos. |
| Modo 2 análisis | Evaluación de calidad y modelo PyTorch offline. No hay modelo entrenado publicado ni inferencia en línea conectada al firmware. |
| Modo 3 original | Rutina cíclica de cinco servos, sin EMG, LO, calibración ni BOOT. Copia exacta de la fuente local indicada, SHA-256 `D92EA4…32EA48`. |
| Modo 3 principal | Único controlador Modo 3 que lee EMG: multigesto con patrones calibrados, LEDs y protección de armado corregida a nivel de fuente. ZIP de origen identificado por hash; no se validó con una placa. |
| Datos | Cinco CSV originales, conservados byte a byte. No hay salidas derivadas publicadas en `data/processed_results/`. |
| KiCad | Dos esquemáticos editables de referencia con ERC distinto de cero; no existe esquema verificable de Modo 1 ni del controlador LED. |
| CAD | Selección de 23 STL; set incompleto, sin ensamble, ajuste o impresión verificados. |

## Evidencia

Las compilaciones, pruebas offline, hashes, filtros y rutas se registran en el checkpoint de reconciliación y en `docs/REPRODUCIBILITY.md`. Esas verificaciones no prueban muestreo real, cableado, movimiento, seguridad eléctrica, ajuste mecánico, respuesta humana ni desempeño entre personas/sesiones.

Los resultados del artículo interno que se generaron con el firmware V4 permanecen ligados al firmware/commit V4 histórico; no se atribuyen al controlador multigesto.
