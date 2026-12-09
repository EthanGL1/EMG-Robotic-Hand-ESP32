# Trazabilidad de resultados de firmware históricos

El código Modo 3 que se retiró del árbol activo no se elimina del historial Git. La consolidación no reescribe resultados científicos ni los atribuye al firmware nuevo.

## V4 y borrador científico

- Commit de referencia previo a esta consolidación: `2936ed0d1b4000f90744262fc04abe9a587568ee`.
- Ruta de V4 en ese árbol: `firmware/mode3/v4_baseline/mano_abrir_cerrar_v4_latency/mano_abrir_cerrar_v4_latency.ino`.
- SHA-256 de ese sketch: `7DDE591F814926AF29CE57D8F5196C8C031A27801D86DD025995982FABC8EBF7`.
- El borrador del artículo local identifica V4 como base de los resultados anteriores. El artículo interno no forma parte de este repositorio y no se recalcularon sus resultados en esta publicación.
- Los archivos del árbol actual contienen solo el controlador original de apertura/cierre y `multigesture_led_controller`. Ninguno hereda las métricas o resultados del manuscrito V4.

## Recuperación histórica

Consulta el commit referenciado o usa `git show <commit>:<ruta>` para inspeccionar el sketch anterior en una copia de trabajo. No restaures V4 en el árbol activo como una tercera variante sin un objetivo experimental independiente y una revisión nueva.

No se usó compilación, simulación ni estudio físico de V4 para validar el controlador actualizado. Sus resultados son evidencia histórica dependiente del protocolo, dataset y versión que los produjeron.
