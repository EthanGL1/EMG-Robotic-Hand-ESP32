# Datos y modelos

## Datos sEMG

El repositorio contiene cinco registros originales de sEMG en [datos/datos_originales](../datos/datos_originales/) y 24 submuestras equilibradas derivadas en [datos/muestras_equilibradas](../datos/muestras_equilibradas/). El propietario confirmó que cuenta con autorización para la distribución pública de ambos conjuntos. Esta confirmación no equivale a una aprobación ética ni establece una licencia general de reutilización. La ausencia de nombres en los esquemas no demuestra anonimización; consulta [Privacidad y datos](PRIVACIDAD_Y_DATOS.md).

| Archivo | Registros | Canales | Esquema de columnas | Finalidad |
|---|---:|---|---|---|
| `emg_20261124_095357.csv` | 9.740 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo y gesto anular, captura monocanal. |
| `emg_20261124_095444.csv` | 296.860 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo, gestos de dedos y puño, captura monocanal. |
| `emg_20261124_134402.csv` | 72.083 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo, gestos de dedos y puño, captura monocanal. |
| `emg_20261124_163514.csv` | 296.875 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo, gestos de dedos y puño, captura monocanal. |
| `emg_dual_20261124_174114.csv` | 405.905 | `flexores_mV`, `extensores_mV` | `t_ms`, `flexores_mV`, `extensores_mV`, `etiqueta`, `clase_id`, `repeticion`, `fase`, `tiempo_fase_ms` | Captura simultánea de dos canales con etiquetas de gesto y fase. |

El conjunto original suma 1.081.463 filas de datos, sin contar encabezados. La finalidad se limita a documentar registros etiquetados para análisis offline; no se infiere un resultado de desempeño físico a partir de ellos.

## Submuestras equilibradas

El paquete contiene 24 CSV, cada uno con 98.000 filas de datos, 14 ensayos y ocho columnas: t_ms, flexores_mV, extensores_mV, etiqueta, clase_id, repeticion, fase y tiempo_fase_ms. Cada muestra contiene dos ensayos por cada uno de siete gestos, con reposo previo. En total son 2.352.000 filas. Los archivos, instrucciones y manifiestos están en [datos/muestras_equilibradas](../datos/muestras_equilibradas/README.md).

El paquete agrupa los ensayos por seis registros de origen. Su campo de identidad de participante está marcado como no confirmado. Una nota de revisión previa describe dos participantes y 18 bloques para un conjunto de referencia, pero no proporciona un mapeo verificable con estos archivos. Para evitar fuga entre entrenamiento y prueba, agrupa por grabación de origen como mínimo y no afirmes validación interparticipante sin IDs reales.

Las herramientas de análisis admiten esquemas con etiqueta/repeticion y mV, o con los canales flexores_mV/extensores_mV. El protocolo D3/V3 usa movement/repetition y emg1_mV/emg2_mV; no se transforma automáticamente porque las etiquetas y la semántica de repetición no son equivalentes. Cada identificador de repetición debe corresponder a una sola etiqueta. El analizador de machine learning requiere al menos cuatro repeticiones válidas por clase para cuatro pliegues.

## Adquisición y productos derivados

OWO 3.2.0 captura tramas D3/V3 y guarda archivos localmente en `datos/datos_originales/`. Las utilidades seriales auxiliares usan rutas resueltas por `software/project_paths.py`. Los resultados derivados pertenecen a `datos/resultados/`, carpeta local ignorada por Git.

## Modelo offline

El modelo PyTorch permite regresión logística o una MLP y extrae un vector de características por repetición. La validación cruzada estratificada aleatoria puede repartir repeticiones de la misma sesión entre pliegues; por ello no demuestra generalización a personas o sesiones nuevas. El programa rechaza las combinaciones de etiquetas y formatos que no cumplen el esquema esperado.

El archivo de modelo `.pt` no se distribuye ni se carga en firmware. El controlador de la mano no ejecuta inferencia PyTorch.
