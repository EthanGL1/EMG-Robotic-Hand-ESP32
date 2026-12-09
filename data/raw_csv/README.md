# Grabaciones sEMG de origen

Este directorio conserva las cinco grabaciones CSV incluidas con el código de Windows. Los archivos son datos de señal sin transformación; los scripts de análisis deben guardar sus productos en `data/processed_results/` y registrar el nombre del archivo de entrada y los parámetros usados.

| Archivo | Canales de señal | Filas de datos |
|---|---|---:|
| `emg_20261124_095357.csv` | `mV` | 9,740 |
| `emg_20261124_095444.csv` | `mV` | 296,860 |
| `emg_20261124_134402.csv` | `mV` | 72,083 |
| `emg_20261124_163514.csv` | `mV` | 296,875 |
| `emg_dual_20261124_174114.csv` | `flexores_mV`, `extensores_mV` | 405,905 |

Los archivos de un canal usan las columnas `t_ms,mV,etiqueta,repeticion`. El archivo dual usa `t_ms,flexores_mV,extensores_mV,etiqueta,clase_id,repeticion,fase,tiempo_fase_ms`. Las filas son muestras temporales y no sujetos independientes. El formato y las etiquetas originales se conservan.

No hay un modelo entrenado ni métricas de generalización asociadas a estos archivos. No interpretes repeticiones de una grabación como participantes independientes.
