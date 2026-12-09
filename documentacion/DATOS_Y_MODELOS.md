# Datos y modelos

## Datos sEMG

El repositorio publica cinco registros originales de origen humano en [`datos/datos_originales/`](../datos/datos_originales/). El propietario y administrador declaró el 9 de diciembre de 2026 que cuenta con los permisos de las personas participantes para su distribución pública. La revisión de los encabezados y campos de texto no encontró campos directos de identidad o contacto; las etiquetas son categorías de gestos y fases. Esta declaración no constituye ni afirma aprobación de un comité de ética. Los registros no se modificaron; sus sumas de verificación constan en [`SHA256SUMS.txt`](../SHA256SUMS.txt) y [`MANIFIESTO_DE_PUBLICACION.csv`](MANIFIESTO_DE_PUBLICACION.csv).

| Archivo | Registros | Canales | Esquema de columnas | Finalidad |
|---|---:|---|---|---|
| `emg_20261124_095357.csv` | 9.740 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo y gesto anular, captura monocanal. |
| `emg_20261124_095444.csv` | 296.860 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo, gestos de dedos y puño, captura monocanal. |
| `emg_20261124_134402.csv` | 72.083 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo, gestos de dedos y puño, captura monocanal. |
| `emg_20261124_163514.csv` | 296.875 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Reposo, gestos de dedos y puño, captura monocanal. |
| `emg_dual_20261124_174114.csv` | 405.905 | `flexores_mV`, `extensores_mV` | `t_ms`, `flexores_mV`, `extensores_mV`, `etiqueta`, `clase_id`, `repeticion`, `fase`, `tiempo_fase_ms` | Captura simultánea de dos canales con etiquetas de gesto y fase. |

El conjunto suma 1.081.463 filas de datos, sin contar encabezados. La finalidad se limita a documentar registros etiquetados para análisis offline; no se infiere un resultado de desempeño físico a partir de ellos.

Las herramientas admiten esquemas históricos con `etiqueta`/`repeticion` y `mV`, o con los canales `flexores_mV`/`extensores_mV`. El protocolo D3/V3 usa `movement`/`repetition` y `emg1_mV`/`emg2_mV`; no se transforma automáticamente porque las etiquetas y la semántica de repetición no son equivalentes. Cada identificador de repetición debe corresponder a una sola etiqueta. El analizador de machine learning requiere al menos cuatro repeticiones válidas por clase para cuatro pliegues.

## Adquisición y productos derivados

OWO 3.2.0 captura tramas D3/V3 y guarda archivos localmente en `datos/datos_originales/`. Las utilidades de adquisición anteriores usan rutas resueltas por `software/project_paths.py`. Los resultados derivados pertenecen a `datos/resultados/`, carpeta local ignorada por Git.

## Modelo offline

El modelo PyTorch permite regresión logística o una MLP y extrae un vector de características por repetición. La validación cruzada estratificada aleatoria puede repartir repeticiones de la misma sesión entre pliegues; por ello no demuestra generalización a personas o sesiones nuevas. El programa rechaza las combinaciones de etiquetas y formatos que no cumplen el esquema esperado.

El archivo de modelo `.pt` no se distribuye ni se carga en firmware. El controlador de la mano no ejecuta inferencia PyTorch.
