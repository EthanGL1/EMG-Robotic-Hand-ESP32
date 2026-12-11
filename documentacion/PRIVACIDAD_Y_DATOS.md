# Privacidad y datos humanos

## Datos publicados y permisos

El único conjunto sEMG publicado en el árbol actual consta de 24 submuestras equilibradas en datos/muestras_equilibradas/. El propietario del repositorio confirmó que cuenta con autorización de las personas participantes para su distribución pública. No se publican documentos personales de participantes; esta confirmación no equivale a un consentimiento adjunto ni a una aprobación de un comité de ética.

Las señales son datos fisiológicos de origen humano. La revisión de nombres, encabezados y campos de identificación visibles no encontró nombres ni datos de contacto directos. Esto no constituye una evaluación completa de reidentificación ni demuestra anonimización. No se asigna una licencia general de reutilización.

## Unidad de datos e identidad

Las 24 submuestras pertenecen a seis grupos de grabación, R01–R06, y están asignadas a dos participantes seudonimizados, 12 muestras por cada uno: P01 = R01–R03/M01–M12; P02 = R04–R06/M13–M24. Cada CSV contiene 14 ensayos; ni los archivos ni los ensayos son sujetos independientes.

La correspondencia se verificó contra el [README del paquete equilibrado del repositorio fuente](https://github.com/Yehudha-kennedy/project6-emg-robotic-hand/blob/main/datos/submuestras_equilibradas/README.md), las carpetas `datos/grabaciones/participante1/` y `datos/grabaciones/participante2/`, y los hashes/tamaños de los 24 archivos. Los seis registros R01–R06 están repartidos en tres por participante. Los 18 bloques del repositorio fuente son tres particiones por grabación y nueve por participante; no son 18 sujetos y no forman parte del paquete publicado aquí. La asignación se basa en la trazabilidad de archivos, no en semejanza biométrica de las señales.

El paquete entregado conserva sin alterar sus datos originales el campo `participante_id=no_confirmado`. Los manifiestos de este repositorio añaden `participante_id_asignado` con P01/P02 según el cruce verificado. P01 y P02 son etiquetas seudonimizadas; no revelan identidades civiles.

## Uso y nuevas publicaciones

Para análisis predictivos, separa entrenamiento y prueba por `participante_id_asignado` cuando el objetivo sea estimar generalización entre participantes. Con solo dos participantes, reporta resultados descriptivos por participante y limita cualquier estimación agrupada. Para particiones dentro de participante, agrupa como mínimo por registro de origen y no distribuyas ensayos de una misma grabación entre entrenamiento y prueba.

Antes de añadir otras capturas, modelos o resultados humanos, confirma que los permisos cubran el tipo de dato, su publicación y el uso previsto; revisa también los requisitos institucionales aplicables. Si se detecta información directa de identificación o una restricción de redistribución, no publiques el archivo afectado.

## Alcance de la retirada del historial de GitHub

Comprobación del 10 de diciembre de 2026: el árbol y el historial alcanzable de `main` contienen las 24 submuestras publicadas y no contienen los cinco CSV anteriores. Los refs internos `refs/pull/2/head` (`f1e7e57703f92cd0f7ec82eb1c55ef49a351c914`), `refs/pull/3/head` (`d380bbba3d6689d18db5dfae8e77877de366238b`) y `refs/pull/4/head` (`a231a8b02c940fbc5611009d4f3a0a0170d4ca07`) siguen apuntando a commits cuyos árboles incluyen los cinco archivos. El ref de PR #1 no los incluye.

La consulta del historial por ruta identifica `95099690b04a1a44a355a365895af5d847971560` como un commit que añadió las cinco rutas originales; `055c6d4fa98489c9811bbd64c724684f68fc04c3` las renombró. Estos datos de procedencia no sustituyen el informe de `git-filter-repo` requerido por el flujo de Support.

Para obtener el dato solicitado por Support se ejecutó `git-filter-repo` 2.47.0 con `--sensitive-data-removal` en una copia local aislada que incluyó `main` y los refs de PR #1–#4. El archivo local `first-changed-commits` identifica `4fbe34b94830beff7ad95cb96c358d9205ee77cf` como primer commit modificado y registra su correspondencia local con `09d2e98c0524f8cfdc93fe8d8a0e5ca63be5a6c2`. Tras el filtro, se comprobó que los cinco nombres de archivo ya no aparecen en el historial ni en los árboles de esos refs del clon. El clon filtrado y ese informe no se publicaron; `main` y el remoto no se reescribieron en esta operación.

Los refs `refs/pull/*` son administrados por GitHub y son de solo lectura; un push normal o forzado a `main` no los elimina. La [guía de GitHub para retirar datos sensibles](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) indica que el flujo de purga contempla una reescritura del historial, la limpieza de las demás referencias y una solicitud a Support con los números de PR afectados y el informe `First Changed Commit(s)`. Support puede dereferenciar o eliminar PR afectados, ejecutar la recolección de basura del servidor y retirar vistas almacenadas en caché; no elimina datos que considere no sensibles y solo ayuda con datos sensibles cuando el riesgo no puede mitigarse de otra forma. No se ha enviado una solicitud a Support ni se ha confirmado una purga del lado del servidor. La comprobación remota de esta fecha sigue encontrando los cinco CSV en `refs/pull/2/head`, `refs/pull/3/head` y `refs/pull/4/head`. Por ello, solo puede afirmarse que el árbol e historial alcanzable de `main` están limpios; no se puede afirmar que los archivos hayan desaparecido de todas las referencias, cachés o almacenamiento de GitHub.
