# Problemas y limitaciones conocidas

## Controlador multigesto

- La secuencia temporizada puede terminar con `listo=true` aunque el reposo, puño y apertura no se separen bien. Solo medio/pulgar aplican verificaciones internas de repeticiones y separación. No se añadieron umbrales de calidad arbitrarios.
- La nueva variante no lee LO y no tiene detección de electrodo suelto. GPIO32/33/26/27/14 son salidas LED en esa variante; el sketch separado de diagnóstico asigna GPIO32/18 a LO+ y GPIO33/19 a LO−.
- El interlock bloquea movimiento por software hasta 20 decisiones consecutivas de reposo y `Servo.attach()` ahora se retrasa hasta ese punto. Esto no demuestra inmovilidad física: al conectar PWM los servos pueden cambiar de posición y conservan alimentación mientras estén conectados. El tiempo real y la respuesta deben verificarse en hardware.
- Los LEDs muestran la clase detectada en la operación normal y están representados en la hoja actual con ánodos a GPIO y cátodos a GND común, con salidas activas en HIGH. No se identificó el modelo de indicador ni se verificó limitación de corriente integrada.
- BOOT y `Servo.detach()` detienen el PWM, no la energía de la fuente de servos.
- Los ángulos son valores de código, no límites mecánicos validados. El pulgar invierte sentido respecto de otros dedos.

## Rutina original de servos

- El archivo local seleccionado alterna los cinco servos entre 0° y 180° cada 3 s. No adquiere EMG, no comprueba topes ni tiene apagado por botón. No es el controlador EMG y no debe probarse en una mano montada/alimentada antes de verificar que esos ángulos no dañen el mecanismo.

## Fuentes KiCad y BOM

La hoja actual del Modo 3 se alinea con los GPIO del firmware y procede de la hoja fuente más reciente; véase hardware/kicad/README.md. La netlist no equivale a revisión física: la hoja todavía deja señales LO/SND y pines de placa sin conexión, muestra pines de alimentación sin una fuente/driver plenamente definido y conserva discrepancias de símbolos de conectores. No se ha verificado el cableado, la corriente de servos, las protecciones ni la seguridad.

La hoja representa ánodos LED a GPIO y cátodos a GND común, activos en HIGH; el usuario reporta que no hay resistencias externas de 330 ohmios. No se identificó si los indicadores integran limitación de corriente. Si son LED desnudos, no conectes ni energices esa topología directa; verifica el componente y limita la corriente según sus especificaciones y los límites del ESP32. La fuente de servos y la conexión común de tierras también requieren revisión.

## Modelo offline y evidencia

La validación aleatoria usa vectores de rasgos de repeticiones del material disponible; no hay una partición independiente por persona o sesión. El filtro bidireccional ahora procesa cada segmento de movimiento/reposo de forma aislada, de modo que una repetición vecina no aporta contexto al filtrado; la correlación entre ensayos de una misma sesión aún limita la inferencia. No interpretes estas métricas como rendimiento entre sesiones o personas.

El entrenador acepta actualmente los CSV históricos con `etiqueta`/`repeticion` y `mV` o los canales duales históricos. No consume directamente los CSV D3/V3 del Modo 1; el código los rechaza para evitar asignar etiquetas o agrupar repeticiones sin una adaptación validada. Las grabaciones parciales con menos de cuatro repeticiones válidas para alguna clase tampoco son aptas para la configuración actual de cuatro pliegues.

## Mecánica e impresión

El paquete STL es una selección incompleta. No hay CAD paramétrico, STEP, G-code ni perfil ligado a impresora y filamento identificados. La escala, el ajuste del adaptador, el recorrido de tendones, las holguras, la resistencia y el ensamblaje siguen sin validar. Usa una prueba de banco sin energía antes de probar movimiento.
