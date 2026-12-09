# Diseño electrónico en KiCad

El directorio `control_multigesto/` contiene el esquemático editable vigente del controlador Modo 3, su archivo de proyecto y un PDF de consulta. Las hojas históricas no forman parte del diseño activo; sus archivos originales se conservan en el historial Git.

## Correspondencia con el firmware

El esquema representa dos entradas EMG (GPIO34 y GPIO35), cinco servos (GPIO23, 22, 21, 19 y 18), un pulsador a GPIO0 y cinco LED en GPIO32, 33, 26, 27 y 14. El firmware activa los LED en HIGH. Los colores documentados son verde para reposo, azul para puño, rojo para abrir, blanco para medio y amarillo para pulgar. El esquema corresponde al Modo 3 multigesto; no representa el protocolo serial D3/V3 del Modo 1.

## Límites de diseño

El esquema no es una PCB fabricable. Las señales LO/SND y algunos pines no usados permanecen sin conexión. No se identificó la limitación de corriente de los LED ni la fuente real de los servos. El reporte ERC contiene infracciones; KiCad no valida el cableado físico, la corriente, el aislamiento, la seguridad ni el movimiento.

El usuario reportó que no hay resistencias externas de 330 ohmios. Si los LED son componentes desnudos, no los conectes directamente entre GPIO y GND: verifica el componente y limita la corriente conforme a sus especificaciones y los límites del ESP32. La alimentación de servos requiere una fuente protegida dimensionada para los actuadores reales.

Consulta el [mapa de pines](../../documentacion/ASIGNACION_DE_PINES.md) y la [BOM](../materiales_y_costos/README.md) antes de preparar un montaje. El PDF es una vista de referencia; el `.kicad_sch` es la fuente editable.
