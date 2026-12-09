# Datos y modelos

## Datos sEMG

Los registros humanos originales se mantienen en almacenamiento local privado y no forman parte de esta publicación mientras sus permisos de redistribución no estén documentados. `data/raw_csv/` contiene instrucciones; Git ignora los archivos CSV locales. Usa solamente datos cuyo uso y procesamiento estén autorizados, y conserva la fuente original sin alterar sus encabezados ni bytes.

Las herramientas admiten esquemas históricos con `etiqueta`/`repeticion` y `mV`, o con los canales `flexores_mV`/`extensores_mV`. El protocolo D3/V3 usa `movement`/`repetition` y `emg1_mV`/`emg2_mV`; no se transforma automáticamente porque las etiquetas y la semántica de repetición no son equivalentes. Cada identificador de repetición debe corresponder a una sola etiqueta. El analizador de machine learning requiere al menos cuatro repeticiones válidas por clase para cuatro pliegues.

## Adquisición y productos derivados

OWO 3.2.0 captura tramas D3/V3 y guarda archivos localmente en `data/raw_csv/`. Las utilidades de adquisición anteriores usan rutas resueltas por `software/project_paths.py`. Los resultados derivados pertenecen a `data/processed_results/`, carpeta local ignorada por Git.

## Modelo offline

El modelo PyTorch permite regresión logística o una MLP y extrae un vector de características por repetición. La validación cruzada estratificada aleatoria puede repartir repeticiones de la misma sesión entre pliegues; por ello no demuestra generalización a personas o sesiones nuevas. El programa rechaza las combinaciones de etiquetas y formatos que no cumplen el esquema esperado.

El archivo de modelo `.pt` no se distribuye ni se carga en firmware. El controlador de la mano no ejecuta inferencia PyTorch.
