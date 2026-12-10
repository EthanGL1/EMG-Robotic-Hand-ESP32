# Registros sEMG originales

Esta carpeta contiene cinco CSV originales de sEMG de origen humano. El propietario del repositorio confirmó que cuenta con autorización para su distribución pública. Esa confirmación no se presenta como documento de consentimiento ni como aprobación ética. Los archivos conservan sus nombres y contenidos.

Los campos visibles describen tiempos, canales, etiquetas y repeticiones; esto no constituye una evaluación integral del riesgo de reidentificación ni permite afirmar anonimización. No se asigna una licencia general de reutilización a los datos.

| Archivo | Registros | Canales sEMG | Columnas | Finalidad experimental |
|---|---:|---|---|---|
| `emg_20261124_095357.csv` | 9.740 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal etiquetado de reposo y gesto anular. |
| `emg_20261124_095444.csv` | 296.860 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_20261124_134402.csv` | 72.083 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_20261124_163514.csv` | 296.875 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_dual_20261124_174114.csv` | 405.905 | `flexores_mV`, `extensores_mV` | `t_ms`, `flexores_mV`, `extensores_mV`, `etiqueta`, `clase_id`, `repeticion`, `fase`, `tiempo_fase_ms` | Registro simultáneo de dos canales, con etiquetas de gesto y fase experimental. |

El total es de 1.081.463 registros. Las cantidades son filas de datos, sin contar encabezados. Conserva los CSV originales sin modificar. Los analizadores aceptan esquemas de columnas distintos al protocolo D3/V3; consulta [datos y modelos](../../documentacion/DATOS_Y_MODELOS.md), ya que este protocolo no se convierte automáticamente al esquema de entrenamiento.

Las 24 submuestras equilibradas derivadas disponibles están documentadas por separado en [datos/muestras_equilibradas](../muestras_equilibradas/README.md). No son 24 participantes ni reemplazan los archivos originales.

Los tamaños y SHA-256 se registran en [SHA256SUMS.txt](../../SHA256SUMS.txt) y [MANIFIESTO_DE_PUBLICACION.csv](../../documentacion/MANIFIESTO_DE_PUBLICACION.csv).
