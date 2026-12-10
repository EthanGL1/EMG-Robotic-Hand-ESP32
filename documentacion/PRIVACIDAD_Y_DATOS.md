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
