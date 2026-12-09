# Datos y modelos

## Grabaciones crudas

Los cinco CSV originales se conservan byte a byte en `data/raw_csv/` con hashes y columnas descritos en `data/raw_csv/README.md`. Cuatro usan `t_ms,mV,etiqueta,repeticion`; uno dual usa `t_ms,flexores_mV,extensores_mV,etiqueta,clase_id,repeticion,fase,tiempo_fase_ms`.

Los archivos contienen series de EMG con etiquetas de tarea. Sus repeticiones temporales no son sujetos independientes. El dueño del repositorio pidió que este conjunto existente se mantuviera; no se añadieron grabaciones en esta publicación. Los metadatos de consentimiento/ética y la identidad de la persona no se determinan mediante hashes o cabeceras. Revisa autorización antes de publicar cualquier sesión nueva.

El entrenador offline solo acepta el esquema histórico `etiqueta`/`repeticion` con señal `mV` o el par `flexores_mV`/`extensores_mV`. La adquisición actual D3/V3 usa `movement`/`repetition` y `emg1_mV`/`emg2_mV`; no es directamente compatible. El programa la identifica y termina con un mensaje explicativo porque no se ha aprobado una conversión de etiquetas o semántica de repetición. Cada ID de repetición debe asociarse a una sola etiqueta de movimiento. La validación estratificada de cuatro pliegues exige al menos cuatro repeticiones válidas por clase; los CSV parciales pueden no cumplir ese mínimo.

## Procesamiento y productos derivados

- OWO 3.2.0 captura D3/V3, visualiza y guarda CSV/JSON en `data/raw_csv/`.
- Las utilidades de texto anteriores guardan datos de adquisición en la misma ubicación mediante `software/project_paths.py`.
- El modelo Torch toma ruta explícita o busca `emg_*.csv` en `data/raw_csv/`; sus artefactos se guardan en `data/processed_results/`.
- El directorio de resultados está vacío salvo su README. No se publica modelo entrenado ni métricas nuevas.

## Modelo offline

La implementación usa PyTorch para regresión logística o MLP configurable y características por ensayo. `RepeatedStratifiedKFold` divide filas de la matriz de rasgos (un vector por repetición), no grupos de participante/sesión. El filtro offline bidireccional procesa segmentos aislados por repetición, pero varios ensayos de una misma sesión pueden repartirse entre pliegues. Cualquier número histórico de exactitud requiere repetir el análisis con grupos independientes antes de interpretarlo como generalización. Las validaciones de entrada fallan si se mezclan clases bajo un mismo ID de repetición, no hay dos clases o una clase no alcanza el mínimo para los pliegues.

El artefacto `.pt` de entrenamiento no se consume en el firmware. El modo de mano no es un sistema de inferencia Torch.
