# Problemas y limitaciones conocidas

## Controlador multigesto

- La secuencia temporizada puede terminar con `listo=true` aunque el reposo, puño y apertura no se separen bien. Solo medio/pulgar aplican verificaciones internas de repeticiones y separación. No se añadieron umbrales de calidad arbitrarios.
- La nueva variante no lee LO y no tiene detección de electrodo suelto. GPIO32/33/26/27/14 son salidas LED en esa variante; el controlador original asigna GPIO32/33/25/26 a LO.
- Se corrigió el interlock de fuente para que los gestos no actualicen pose ni servo antes de 20 decisiones de reposo consecutivas. El tiempo real debe verificarse en hardware.
- Los LEDs muestran la clase detectada en la operación normal, pero existen solo como salidas GPIO en código. No se encontró un esquemático LED, resistencias especificadas ni verificación de conexión.
- BOOT y `Servo.detach()` detienen el PWM, no la energía de la fuente de servos.
- Los ángulos son valores de código, no límites mecánicos validados. El pulgar invierte sentido respecto de otros dedos.

## Rutina original de servos

- El archivo local seleccionado alterna los cinco servos entre 0° y 180° cada 3 s. No adquiere EMG, no comprueba topes ni tiene apagado por botón. No es el controlador EMG y no debe probarse en una mano montada/alimentada antes de verificar que esos ángulos no dañen el mecanismo.

## Fuentes KiCad y BOM

Los esquemáticos incluidos no corresponden a los sketches activos del Modo 3 ni al montaje D3/V3. Baseline ERC: 31 errores/7 avisos; alternativa sin LO ERC: 39 errores/9 avisos en KiCad 10.0.7. Los errores requieren inspección eléctrica, no ocultación con etiquetas. No se ha verificado físicamente circuito, conectores, pinout de breakout o corriente de servos.

La BOM no puede especificar valores de resistencias LED hasta confirmar color, `Vf`, corriente permitida, tipo de LED, fuente y tolerancias GPIO. El valor de alimentación/consumo de servos y el SKU exacto de módulos/placa son desconocidos.

## Modo 2 y datos

El modelo PyTorch es exploratorio offline. Divide filas y repeticiones aleatorias del mismo registro, usa filtros sobre la serie y no hace partición agrupada por sesión/persona. No afirma generalización independiente ni está integrado al ESP32.

Consentimiento/ética y anonimización de los cinco CSV no se pueden verificar solo con el hash y el esquema. No se agregaron nuevas grabaciones en este release.

## Fabricación y pruebas físicas

Las 23 mallas no son un kit validado completo. No se conoce impresora/slicer/material final, no hay G-code ni ajuste de tendones/servos verificado. Falta validación de adquisición, aislamiento, latencia, potencia, movimiento, estabilidad, ensamble, impresión y seguridad.
