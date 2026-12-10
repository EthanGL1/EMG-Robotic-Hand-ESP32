# Registros sEMG publicados

Esta carpeta contiene cinco archivos CSV originales de sesiones experimentales del proyecto. El propietario y administrador del repositorio declaró el 9 de diciembre de 2026 que cuenta con los permisos de las personas participantes para su distribución pública. No se publican identidades ni datos de contacto en estos archivos. Esta declaración de autorización no afirma que exista aprobación de un comité de ética.

La revisión de encabezados y campos de texto no encontró campos directos de identidad o contacto; las etiquetas corresponden a gestos o fases experimentales. Los registros conservan su contenido original. Los tamaños y SHA-256 se registran en [`../../SHA256SUMS.txt`](../../SHA256SUMS.txt) y [`../../documentacion/MANIFIESTO_DE_PUBLICACION.csv`](../../documentacion/MANIFIESTO_DE_PUBLICACION.csv).

| Archivo | Registros | Canales sEMG | Columnas | Finalidad experimental |
|---|---:|---|---|---|
| `emg_20261124_095357.csv` | 9.740 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal etiquetado de reposo y gesto anular. |
| `emg_20261124_095444.csv` | 296.860 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_20261124_134402.csv` | 72.083 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_20261124_163514.csv` | 296.875 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_dual_20261124_174114.csv` | 405.905 | `flexores_mV`, `extensores_mV` | `t_ms`, `flexores_mV`, `extensores_mV`, `etiqueta`, `clase_id`, `repeticion`, `fase`, `tiempo_fase_ms` | Registro simultáneo de dos canales, con etiquetas de gesto y fase experimental. |

El total es de 1.081.463 registros. Las cantidades son filas de datos, sin contar encabezados. Conserva los CSV originales sin modificar. Los analizadores aceptan esquemas de columnas distintos al protocolo D3/V3; consulta [datos y modelos](../../documentacion/DATOS_Y_MODELOS.md), ya que este protocolo no se convierte automáticamente al esquema de entrenamiento.
