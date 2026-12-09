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

Los cinco CSV sEMG originales están publicados con autorización de distribución declarada por el propietario, quien afirma contar con permisos de las personas participantes. La revisión no encontró identificadores directos en encabezados o campos categóricos; las señales siguen siendo datos fisiológicos de origen humano. Esta autorización no implica aprobación de un comité de ética. No publiques otros registros o derivados identificables sin autorización.
