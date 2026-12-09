# Estado científico

El proyecto es un prototipo de ingeniería para adquirir sEMG y controlar una mano mecánica. La evidencia publicada debe separarse por versión de firmware y por etapa de validación.

## Afirmaciones soportadas

- El Modo 1 contiene un grabador de dos canales con protocolo D3/V3 y un pipeline offline para inspección/procesamiento.
- Los dos sketches Modo 3 activos tienen mapas de pin y lógicas distintas descritas en documentación.
- El multigesto usa umbrales y patrones de envolvente calibrados. El detector del medio requiere una comprobación interna de repetición; el pulgar solo se habilita con separación interna suficiente. No es una red neuronal.
- Los CSV contienen muestras y etiquetas de sesiones experimentales; no son sujetos independientes ni una validación clínica.

## Resultados históricos

Los resultados del borrador de artículo asociados al controlador V4 siguen atribuibles al código V4 y commit histórico señalados en `HISTORICAL_VERSION_TRACEABILITY.md`. La consolidación, los cambios de LED/interlock y las pruebas de software no revalidan ni reproducen esos resultados. El borrador interno no se incluye en el repositorio público.

## Límites de inferencia

El modelo PyTorch extrae un vector de rasgos por repetición y usa partición estratificada aleatoria dentro de los registros disponibles. No existe una partición independiente por sujeto o sesión. El filtro de fase cero se ejecuta sobre segmentos de movimiento/reposo aislados por repetición; la prueba sintética comprueba que alterar una repetición vecina no cambia los rasgos del ensayo evaluado. Esto no elimina la correlación entre ensayos de una misma sesión ni demuestra generalización. No se ha medido desempeño del controlador con señales nuevas, uso humano, latencia física o comparación equiparada con literatura. No se afirma novedad científica basada en solo dos canales.

No hay resultados físicos de servos, tasa de muestreo, filtrado real, seguridad eléctrica, impresión, ensamblaje o adaptación mecánica en este release. Consulta `DATA_AND_MODELS.md`, `EXPERIMENTAL_PROTOCOL.md` y `KNOWN_ISSUES.md`.
