# Conjunto de 24 submuestras sEMG equilibradas

Este paquete contiene 24 CSV derivados de seis grupos de grabación. No son 24 participantes ni 24 grabaciones independientes. La carpeta incluye los CSV, el archivo de instrucciones de origen y tres manifiestos que describen muestras, ensayos y registros de origen.

## Contenido

- muestras/: 24 CSV, desde M01_R01.csv hasta M24_R06.csv.
- manifest_muestras.csv: una fila por submuestra; conserva el campo de identidad del paquete recibido y añade `participante_id_asignado` con el cruce de procedencia verificado.
- manifest_ensayos.csv: 672 filas que localizan los segmentos de reposo y movimiento.
- registros_origen.csv: seis filas con metadatos de los registros de origen.
- LEEME.txt: instrucciones de preparación preservadas desde el paquete fuente.

Cada CSV tiene 98.000 filas de datos y ocho columnas: t_ms, flexores_mV, extensores_mV, etiqueta, clase_id, repeticion, fase y tiempo_fase_ms. Cada archivo reúne 14 ensayos: dos por cada uno de siete gestos. Incluye 56.000 filas de reposo y 6.000 de cada gesto, aproximadamente 98 segundos a 1.000 Hz nominales.

## Preparación y estructura temporal

Según LEEME.txt, para cada registro y gesto se ordenaron ocho repeticiones por su número original y se distribuyeron dos por submuestra. De cada ensayo se conservaron las primeras 4.000 filas de reposo previo y las primeras 3.000 filas de movimiento. No se interpolaron señales ni se generaron datos sintéticos, ruido o filas duplicadas.

Los ensayos de una submuestra se ordenan cronológicamente, pero no necesariamente son contiguos en la grabación. No se deben filtrar ni construir ventanas que atraviesen límites de ensayo. Los tiempos t_ms pueden conservar saltos o duplicados de origen. Los índices de fila de los manifiestos empiezan en 1 y excluyen la cabecera del CSV. Las fases iniciales de calibración y las fases finales se excluyeron; el manifiesto de origen registra las exclusiones.

## Participantes, registros y bloques

El conjunto principal tiene **24 submuestras de dos participantes seudonimizados: 12 por participante**. La asignación verificable es:

| Participante seudonimizado | Registros de origen | Submuestras | Cantidad |
|---|---|---|---:|
| P01 | R01, R02, R03 | M01–M12 | 12 |
| P02 | R04, R05, R06 | M13–M24 | 12 |

El cruce se tomó del [README del paquete equilibrado del repositorio fuente](https://github.com/Yehudha-kennedy/project6-emg-robotic-hand/blob/main/datos/submuestras_equilibradas/README.md) y se cotejó con la ubicación exacta de M01–M12 en `datos/grabaciones/participante1/` y M13–M24 en `datos/grabaciones/participante2/`. Los 24 archivos publicados coinciden byte por byte con esas rutas del repositorio fuente (hash de blob Git y tamaño). La asignación se basa en procedencia y manifiestos, no en similitud de formas de onda.

El paquete recibido conserva `participante_id=no_confirmado` en sus columnas originales. Las columnas añadidas `participante_id_asignado` expresan el cruce verificado sin modificar las señales ni borrar el valor original. La nota de asignación también se explica en [Privacidad y datos](../../documentacion/PRIVACIDAD_Y_DATOS.md).

El repositorio fuente organiza seis grabaciones en 18 bloques: tres bloques consecutivos por grabación y nueve por participante. Esos bloques son particiones temporales, no personas ni nuevas muestras independientes, y no están incluidos aquí. No se asignaron participantes por tendencias de señal.

## Uso en análisis

Para aprendizaje automático, utiliza `participante_id_asignado` para mantener las muestras de P01 y P02 separadas al evaluar generalización entre participantes. Si se evalúa dentro de participante, agrupa como mínimo por registro de origen y no repartas ensayos de una misma grabación entre entrenamiento y prueba. La asignación de dos participantes no convierte 24 archivos ni 336 ensayos en observaciones independientes; informa los resultados por participante y no presentes validación aleatoria por ensayo como generalización interparticipante.

Las columnas y etiquetas originales se conservan. No se convierten automáticamente al protocolo D3/V3; revisa [Datos y modelos](../../documentacion/DATOS_Y_MODELOS.md) antes de usar estos archivos con el entrenador del repositorio.

## Permisos y procedencia

El propietario del repositorio confirmó que cuenta con autorización para la distribución pública de estas 24 submuestras. El repositorio no publica información personal de participantes ni documentos de consentimiento; esta confirmación no equivale a una aprobación ética. Los datos siguen siendo señales fisiológicas de origen humano y no se les asigna una licencia general de reutilización.

El ZIP original se utilizó para cotejar el paquete. Para evitar duplicar los mismos datos, el repositorio contiene los CSV y manifiestos en formato navegable, no una segunda copia comprimida.

Los SHA-256 y tamaños están en [SHA256SUMS.txt](../../SHA256SUMS.txt) y [el manifiesto de publicación](../../documentacion/MANIFIESTO_DE_PUBLICACION.csv).
