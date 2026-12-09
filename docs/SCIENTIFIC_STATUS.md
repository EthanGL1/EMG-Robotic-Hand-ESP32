# Estado científico

El proyecto es un prototipo de ingeniería para adquirir sEMG y controlar una mano mecánica. La evidencia publicada debe separarse por versión de firmware y por etapa de validación.

## Afirmaciones soportadas

- El Modo 1 contiene un grabador de dos canales con protocolo D3/V3 y un pipeline offline para inspección/procesamiento.
- Los dos sketches Modo 3 activos tienen mapas de pin y lógicas distintas descritas en documentación.
- El multigesto usa umbrales y patrones de envolvente calibrados. El detector del medio requiere una comprobación interna de repetición; el pulgar solo se habilita con separación interna suficiente. No es una red neuronal.
- Los CSV contienen muestras y etiquetas de sesiones experimentales; no son sujetos independientes ni una validación clínica.

## Resultados históricos

Los resultados del borrador local de artículo asociados al controlador V4 siguen atribuibles únicamente al código V4 que los produjo:

- Commit histórico: `2936ed0d1b4000f90744262fc04abe9a587568ee`.
- Ruta en ese commit: `firmware/mode3/v4_baseline/mano_abrir_cerrar_v4_latency/mano_abrir_cerrar_v4_latency.ino`.
- SHA-256 del sketch: `7DDE591F814926AF29CE57D8F5196C8C031A27801D86DD025995982FABC8EBF7`.

El borrador no forma parte del repositorio público y sus resultados no se recalcularon aquí. La consolidación, las regresiones de software y los cambios de LED/interlock no los reproducen ni los validan. Ninguno de los sketches Modo 3 activos hereda esas métricas. Para inspeccionar el archivo histórico, usa `git show <commit>:<ruta>` o un worktree separado según `REPRODUCIBILITY.md`; no restaures V4 como variante activa sin un objetivo y revisión independientes.

## Límites de inferencia

El modelo PyTorch extrae un vector de rasgos por repetición y usa partición estratificada aleatoria dentro de los registros disponibles. No existe una partición independiente por sujeto o sesión. El filtro de fase cero se ejecuta sobre segmentos de movimiento/reposo aislados por repetición; la prueba sintética comprueba que alterar una repetición vecina no cambia los rasgos del ensayo evaluado. Esto no elimina la correlación entre ensayos de una misma sesión ni demuestra generalización. No se ha medido desempeño del controlador con señales nuevas, uso humano, latencia física o comparación equiparada con literatura. No se afirma novedad científica basada en solo dos canales.

No hay resultados físicos de servos, tasa de muestreo, filtrado real, seguridad eléctrica, impresión, ensamblaje o adaptación mecánica en este release. Consulta `DATA_AND_MODELS.md`, `EXPERIMENTAL_PROTOCOL.md` y `KNOWN_ISSUES.md`.
