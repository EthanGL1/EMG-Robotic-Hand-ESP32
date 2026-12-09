# BOM electrónica y materiales

`BOM.csv` distingue elementos reportados, configuraciones de firmware y requisitos aún no identificados. La lista no se reconstruye desde los sketches como si fueran mediciones del hardware.

## Estado conocido

- El código configura dos entradas EMG, cinco servos en control Modo 3 y cinco salidas LED en el controlador actualizado.
- No hay esquema que documente el Modo 1 o el controlador LED completo. Los valores de LED, resistencias, conectores, retorno a tierra, corriente ni montaje no se identificaron.
- El SKU exacto de ESP32, breakout AD8232, electrodos, servo, fuente, cableado y elementos de montaje requiere inspección física.
- La fuente de servos debe dimensionarse con los datos de corriente de los actuadores reales. No alimentes servos desde 3V3.

Para completar la lista, registra fabricante/modelo, cantidad medida, URL/factura cuando exista, tensión/corriente, conector, valor y estado de verificación. No conviertas un GPIO del código en evidencia de que el componente está montado.
