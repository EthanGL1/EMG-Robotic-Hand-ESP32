# Alcance científico y evidencia

El repositorio documenta un prototipo de ingeniería para adquirir señales sEMG y accionar una mano mecánica. Sus fuentes y configuraciones permiten describir el diseño; no prueban funcionamiento físico ni desempeño clínico.

## Resultados y versiones

Los resultados del manuscrito local corresponden a la implementación V4 histórica y no deben atribuirse a los controladores activos. La fuente V4 permanece recuperable en Git:

- Commit: `2936ed0d1b4000f90744262fc04abe9a587568ee`.
- Ruta en ese commit: `firmware/modo_3/v4_baseline/mano_abrir_cerrar_v4_latency/mano_abrir_cerrar_v4_latency.ino`.
- SHA-256 del sketch: `7DDE591F814926AF29CE57D8F5196C8C031A27801D86DD025995982FABC8EBF7`.

El análisis estadístico del material experimental local no demuestra generalización entre participantes o sesiones. No se midieron latencia física, éxito de movimiento, precisión angular, seguridad eléctrica, resistencia o desempeño con electrodos nuevos. El Modo 3 activo usa umbrales y patrones calibrados, no una red neuronal.

## Datos y publicación

Cinco CSV originales de origen humano están disponibles en [`datos/datos_originales/`](../datos/datos_originales/). El propietario y administrador declaró el 9 de diciembre de 2026 que cuenta con los permisos de las personas participantes para su distribución pública. No se afirma aprobación de un comité de ética. La continuidad de filas y repeticiones no equivale a una muestra de participantes independientes ni demuestra generalización. Consulta [datos y modelos](DATOS_Y_MODELOS.md) y [limitaciones técnicas](LIMITACIONES.md) antes de interpretar resultados.
