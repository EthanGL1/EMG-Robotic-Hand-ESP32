# Datos y modelos

## Conjunto sEMG publicado

El único conjunto de señales sEMG publicado en el árbol actual contiene 24 CSV en [datos/muestras_equilibradas](../datos/muestras_equilibradas/README.md). Cada archivo contiene 98.000 filas de datos y 14 ensayos: dos por cada uno de siete gestos, con reposo previo. El total es de 2.352.000 filas. Las columnas originales son t_ms, flexores_mV, extensores_mV, etiqueta, clase_id, repeticion, fase y tiempo_fase_ms.

El paquete incluye 24 muestras, 672 filas de segmentos (reposo y movimiento) y seis registros de origen. La asignación de procedencia es P01 = R01–R03/M01–M12 y P02 = R04–R06/M13–M24: 12 muestras por cada uno de dos participantes seudonimizados. El cruce se verificó con las rutas por participante del repositorio fuente y los hashes/tamaños de los 24 CSV. `participante_id_asignado` contiene esa asignación; `participante_id` conserva el valor original `no_confirmado` del manifiesto recibido. Los 18 bloques de la fuente son tres particiones por grabación; no son sujetos ni se incluyen en este paquete.

La preparación conserva filas y columnas fuente, selecciona por registro y gesto dos repeticiones por submuestra y mantiene límites de ensayo. Los tiempos pueden contener saltos o duplicados. No se deben crear ventanas ni filtrar a través de límites de ensayo; consulta los manifiestos y la guía del conjunto.

El propietario confirmó la autorización de distribución pública de estas 24 submuestras. No se afirma aprobación ética ni anonimización completa y no se asigna una licencia general de reutilización. Consulta [Privacidad y datos](PRIVACIDAD_Y_DATOS.md).

## Análisis y límites de validación

El entrenador offline acepta esquemas con etiqueta/repeticion y mV, o con flexores_mV/extensores_mV. El protocolo D3/V3 usa movement/repetition y emg1_mV/emg2_mV; las etiquetas y la semántica de repetición no son equivalentes y no se convierten automáticamente.

Cada CSV equilibrado contiene dos repeticiones por gesto. Un archivo individual no alcanza el mínimo de cuatro repeticiones válidas por clase que requiere el analizador para cuatro pliegues. El análisis actual no debe describirse como validación interparticipante por el mero hecho de que exista el cruce: cualquier partición entre participantes debe agrupar mediante `participante_id_asignado`; la evaluación dentro de participante debe agrupar al menos por registro de origen.

La validación cruzada estratificada aleatoria puede repartir repeticiones de una misma sesión entre pliegues; no demuestra generalización a nuevas personas o sesiones. El modelo PyTorch es offline, no se distribuye ni se carga en el firmware.

## Capturas y resultados locales

OWO y las utilidades de adquisición guardan nuevas capturas localmente en datos/datos_originales/, directorio ignorado por Git. Los resultados derivados corresponden a datos/resultados/, también ignorado. Las capturas locales no se publican automáticamente.
