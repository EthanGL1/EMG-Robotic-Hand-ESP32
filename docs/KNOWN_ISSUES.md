# Limitaciones técnicas

## Señal y control

- El Modo 1 registra dos canales D3/V3; el objetivo de frecuencia configurado no equivale a una tasa física medida.
- El controlador multigesto no lee las salidas LO del AD8232 ni detecta un electrodo suelto. Las clases dependen de umbrales y patrones calibrados.
- El análisis exploratorio no separa de forma independiente a personas o sesiones. Sus métricas no establecen generalización ni eficacia clínica.

## Seguridad eléctrica y mecánica

- No se identificó la limitación de corriente de los LED representados con ánodos a GPIO y cátodos a GND común. No energices LED desnudos sin un circuito de limitación adecuado.
- La fuente real de servos, su capacidad, protección y conexión común de tierra no están especificadas. `Servo.detach()` y GPIO0/BOOT no desconectan la alimentación ni son un paro de emergencia.
- Los ángulos del código no son topes mecánicos verificados. El sketch de ciclo original ordena 0° y 180° a cinco servos; verifica topes y montaje antes de energizar.

## Fabricación

- Las 23 mallas forman una selección incompleta. No se suministra un CAD paramétrico, STEP, escala validada, perfil universal de laminado ni G-code.
- Ajuste de adaptadores, recorrido de tendones, holguras, carga y ensamble requieren una comprobación de banco sin energía y pruebas físicas apropiadas.

## Datos

Los archivos sEMG humanos originales no se distribuyen mientras no se documente permiso de redistribución. Usa datos autorizados y mantén fuera del paquete público los registros y derivados identificables.
