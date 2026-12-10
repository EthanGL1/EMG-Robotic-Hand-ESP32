# Conjunto de 24 submuestras sEMG equilibradas

Este paquete contiene 24 CSV derivados de seis grupos de grabación. No son 24 participantes ni 24 grabaciones independientes. La carpeta incluye los CSV, el archivo de instrucciones de origen y tres manifiestos que describen muestras, ensayos y registros de origen.

## Contenido

- muestras/: 24 CSV, desde M01_R01.csv hasta M24_R06.csv.
- manifest_muestras.csv: una fila por submuestra.
- manifest_ensayos.csv: 672 filas que localizan los segmentos de reposo y movimiento.
- registros_origen.csv: seis filas con metadatos de los registros de origen.
- LEEME.txt: instrucciones de preparación preservadas desde el paquete fuente.

Cada CSV tiene 98.000 filas de datos y ocho columnas: t_ms, flexores_mV, extensores_mV, etiqueta, clase_id, repeticion, fase y tiempo_fase_ms. Cada archivo reúne 14 ensayos: dos por cada uno de siete gestos. Incluye 56.000 filas de reposo y 6.000 de cada gesto, aproximadamente 98 segundos a 1.000 Hz nominales.

## Preparación y estructura temporal

Según LEEME.txt, para cada registro y gesto se ordenaron ocho repeticiones por su número original y se distribuyeron dos por submuestra. De cada ensayo se conservaron las primeras 4.000 filas de reposo previo y las primeras 3.000 filas de movimiento. No se interpolaron señales ni se generaron datos sintéticos, ruido o filas duplicadas.

Los ensayos de una submuestra se ordenan cronológicamente, pero no necesariamente son contiguos en la grabación. No se deben filtrar ni construir ventanas que atraviesen límites de ensayo. Los tiempos t_ms pueden conservar saltos o duplicados de origen. Los índices de fila de los manifiestos empiezan en 1 y excluyen la cabecera del CSV. Las fases iniciales de calibración y las fases finales se excluyeron; el manifiesto de origen registra las exclusiones.

El paquete reporta seis grupos de grabación, R01–R06. Los manifiestos marcan la identidad de participante como no confirmada. Una nota anterior de revisión mencionó dos participantes y 18 bloques para un conjunto de referencia, pero este paquete no contiene una correspondencia verificable por participante ni los CSV de esos bloques. Por ello, aquí no se afirma que el conjunto represente exactamente a dos personas ni se publican 18 bloques.

## Uso en análisis

Para aprendizaje automático, separa los conjuntos de entrenamiento y prueba por participante real cuando exista una correspondencia verificable. Mientras no exista, agrupa al menos por registro de origen y no repartas segmentos de una misma grabación entre entrenamiento y prueba. No describas una evaluación como interparticipante sin identificadores de participante confirmados. Las 24 submuestras no constituyen 24 sujetos independientes.

Las columnas y etiquetas originales se conservan. No se convierten automáticamente al protocolo D3/V3; revisa [Datos y modelos](../../documentacion/DATOS_Y_MODELOS.md) antes de usar estos archivos con el entrenador del repositorio.

## Permisos y procedencia

El propietario del repositorio confirmó que cuenta con autorización para la distribución pública de estas 24 submuestras. El repositorio no publica información personal de participantes ni documentos de consentimiento; esta confirmación no equivale a una aprobación ética. Los datos siguen siendo señales fisiológicas de origen humano y no se les asigna una licencia general de reutilización.

El ZIP original se utilizó para cotejar el paquete. Para evitar duplicar los mismos datos, el repositorio contiene los CSV y manifiestos en formato navegable, no una segunda copia comprimida.

Los SHA-256 y tamaños están en [SHA256SUMS.txt](../../SHA256SUMS.txt) y [el manifiesto de publicación](../../documentacion/MANIFIESTO_DE_PUBLICACION.csv).
