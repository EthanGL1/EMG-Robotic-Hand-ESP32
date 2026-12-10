# Privacidad y datos humanos

## Decisión de transferencia

No se copiaron al repositorio de Ethan las 24 muestras sEMG, los 18 bloques, las seis grabaciones fuente ni los modelos JSON por participante del repositorio de referencia. La documentación del repositorio de origen indica que son señales humanas y derivados que deben permanecer privados hasta verificar permisos documentados de las personas representadas, requisitos institucionales y derechos de los activos.

Las 24 muestras son unidades vinculadas a seis grabaciones fuente y a dos participantes etiquetados en el conjunto principal; no representan 24 personas independientes. Los 18 bloques son particiones de esas fuentes, no sujetos ni nuevas sesiones independientes. Esta relación debe conservarse si el equipo llega a publicar los datos.

## Datos que ya existían en el repositorio de Ethan

La rama base de Ethan (`0cf5464`) ya contenía cinco CSV originales de sEMG humana. Esta PR no los copia desde el repositorio de referencia. En la revisión no se encontraron consentimientos escritos ni la revisión institucional necesarios para corroborar su publicación. Por eso, el README y el manifiesto ahora registran los permisos como pendientes, no como un hecho verificado.

No encontrar nombres o contactos en encabezados no prueba que una señal fisiológica sea anónima ni que pueda divulgarse. GitHub mantiene público el contenido preexistente de la rama base y su historial: esta PR no resuelve esa exposición. Antes de integrar o anunciar una publicación, el equipo debe confirmar documentalmente los permisos y requisitos aplicables para cada registro. Si no se pueden confirmar, debe restringir el repositorio y evaluar la retirada de los archivos y su historial público; restringir la visibilidad por sí solo no elimina copias previas.

## Condiciones para transferir los datos de referencia

1. Confirmar que el consentimiento de cada participante permite almacenar y divulgar públicamente la señal EMG y sus derivados.
2. Confirmar las condiciones de la institución y, si corresponde, la revisión ética aplicable.
3. Confirmar derechos de publicación para cada grabación, bloque, modelo y material asociado.
4. Documentar cualquier anonimización como evaluación de riesgo; quitar nombres no basta.
5. Si la divulgación no está autorizada, conservar los archivos en el repositorio privado y publicar solo código, esquemas y datos sintéticos claramente identificados.
