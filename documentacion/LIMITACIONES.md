# Limitaciones técnicas

## Señal y control

- El Modo 1 registra dos canales D3/V3; el objetivo de frecuencia configurado no equivale a una tasa física medida.
- El controlador multigesto no lee las salidas LO del AD8232 ni detecta un electrodo suelto. Las clases dependen de umbrales y patrones calibrados.
- El candidato adaptativo tiene vigilancia LO opcional, desactivada por defecto debido a GPIO compartidos con los LED actuales. Sus rutas de LO se prueban solo en simulación; no detectarían pérdida de electrodo en la configuración por defecto.
- La parada por serie del candidato adaptativo es una orden de software; no corta corriente ni sustituye el interruptor físico de la fuente de servos. El sketch no incorpora la interfaz LED del Modo 3 vigente.
- Las pruebas C++ del candidato usan señales sintéticas y un simulador de Arduino. No miden tiempos ADC reales, jitter, corriente, fuerza, latencia física o movimiento.
- El análisis exploratorio no separa de forma independiente a personas o sesiones. Sus métricas no establecen generalización ni eficacia clínica.

## Seguridad eléctrica y mecánica

- No se identificó la limitación de corriente de los LED representados con ánodos a GPIO y cátodos a GND común. No energices LED desnudos sin un circuito de limitación adecuado.
- La fuente real de servos, su capacidad, protección y conexión común de tierra no están especificadas. Conserva un medio físico para desconectar su alimentación.
- Los ángulos del código no son topes mecánicos verificados. El sketch de ciclo original ordena 0° y 180° a cinco servos; verifica topes y montaje antes de energizar.

## Fabricación

- Las 23 mallas forman una selección incompleta. No se suministra un CAD paramétrico, STEP, escala validada, perfil universal de laminado ni G-code.
- Ajuste de adaptadores, recorrido de tendones, holguras, carga y ensamble requieren una comprobación de banco sin energía y pruebas físicas apropiadas.

## Datos

El repositorio distribuye únicamente 24 submuestras sEMG equilibradas, asignadas por procedencia a dos participantes seudonimizados (12 por cada uno), con autorización confirmada por el propietario. Las señales son datos fisiológicos de origen humano; la ausencia de nombres en encabezados no demuestra anonimización. El mapeo de participantes no sustituye una evaluación agrupada ni demuestra generalización; consulta [Privacidad y datos](PRIVACIDAD_Y_DATOS.md) antes de reutilizar o ampliar el conjunto.
