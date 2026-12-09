# Estado del proyecto

**Corte documental:** 9 de diciembre de 2026. La rama de trabajo publicada es chore/repository-reconciliation-20261208; el PR asociado permanece sujeto a revisión.

## Implementaciones

| Área | Estado verificable |
|---|---|
| Modo 1 adquisición | OWO 3.2.0 y firmware D3/V3 de dos canales. 1 kHz y 921600 baud son parámetros configurados, no medidas de placa. |
| Modo 1 apoyo | Sketches separados de diagnóstico AD8232/LO y protocolo serial numérico. Sus pinouts y protocolos no se deben combinar con los demás sketches. |
| Modo 2 análisis | Inspección de señal y modelo PyTorch offline. No se publica un modelo entrenado ni hay inferencia conectada al firmware. |
| Modo 3 ciclo original | Rutina de cinco servos, sin EMG, LO, calibración ni botón. Procedencia y SHA-256 están en firmware/CATALOGO_VERSIONES.md. |
| Modo 3 multigesto | Controlador EMG de cinco servos con aperturas/cierres colectivos y patrones calibrados para medio/pulgar; LEDs activos en HIGH (ánodos a GPIO, cátodos a GND según lo reportado). El PWM se conecta luego de 20 decisiones de reposo; el tipo de indicador, limitación de corriente y funcionamiento físico no están verificados. |
| KiCad | Esquemático editable reciente del Modo 3, su proyecto y PDF de referencia, alineados con el firmware; ERC y revisión física siguen pendientes. No hay hojas dedicadas a D3/V3 ni al ciclo original de servos. Véase hardware/kicad/README.md. |
| Datos | Cinco CSV originales conservados; la integridad se comprueba con SHA256SUMS.txt y data/raw_csv/README.md. |
| CAD | Selección de 23 STL; set incompleto, sin ensamble, ajuste o impresión verificados. |

## Límites de evidencia

La compilación, el análisis estático, las pruebas offline y los hashes no prueban muestreo físico, conexiones eléctricas, aislamiento, respuesta de los electrodos, movimiento o fuerza de servos, latencia mecánica, adaptación anatómica, seguridad o impresión.

Los resultados históricos asociados a V4 siguen ligados a su versión y commit de origen, según docs/HISTORICAL_VERSION_TRACEABILITY.md. No se atribuyen al controlador multigesto actual.
