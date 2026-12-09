# BOM de electrónica y materiales

BOM.csv reúne piezas reportadas, configuraciones de firmware y requisitos pendientes. No es una lista de compra validada ni una lista completa del prototipo ensamblado. Los modelos, cantidades físicas, voltajes, corrientes, proveedores y costos no identificados se mantienen como desconocidos.

La hoja actual de KiCad representa dos AD8232, ESP32, cinco conectores de servo, cinco indicadores de estado y un pulsador a GPIO0. El color reportado es verde para reposo, azul para puño, rojo para relajar/abrir, blanco para medio y amarillo para pulgar. Esto no demuestra que las piezas estén instaladas ni identifica sus modelos.

El usuario reporta ánodos conectados a GPIO32/33/26/27/14 y cátodos a GND común, sin resistencias externas de 330 ohmios. No se comprobó si los indicadores tienen resistencia o driver integrado. Si son LED desnudos, no los conectes directamente entre GPIO y GND; determina la limitación de corriente con la ficha del LED y los límites del ESP32. No se supone ningún valor.

La fuente de 5 V para servos está sin seleccionar. Dimensiona voltaje, corriente, protección, cableado y conectores con las fichas de los servos reales. Conserva una tierra común con la lógica, pero no alimentes los servos desde 3V3 del ESP32. El pulsador GPIO0 es una entrada de software y no un paro de emergencia.

Para completar la BOM, registra fabricante y modelo, cantidad medida, enlace o comprobante cuando exista, tensión/corriente, conector, valor y estado de verificación. No conviertas una asignación de GPIO ni un símbolo de esquemático en prueba de que una pieza está instalada.
