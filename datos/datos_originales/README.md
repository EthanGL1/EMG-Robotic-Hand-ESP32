# Registros sEMG publicados

Esta carpeta contiene cinco CSV originales de sEMG de personas reales que ya estaban versionados en la rama base del repositorio de Ethan; esta PR no los incorpora desde el repositorio de referencia. En esta auditoría no se verificaron consentimientos escritos ni requisitos institucionales de divulgación. El repositorio de referencia incluye una condición de privacidad para sus señales humanas y modelos por participante. Por tanto, este inventario no certifica autorización pública, anonimización ni aprobación ética. La ausencia de nombres o datos de contacto en los encabezados no basta para demostrar que la señal biométrica pueda divulgarse.

La revisión de encabezados y campos de texto no encontró campos directos de identidad o contacto; las etiquetas corresponden a gestos o fases experimentales. Esto no es una evaluación de riesgo de reidentificación ni una autorización de publicación. Antes de mantener estos datos disponibles públicamente, el equipo debe documentar permisos de cada persona representada y revisar los requisitos institucionales. Si no se pueden confirmar, hay que restringir el repositorio y evaluar la retirada de los datos y su historial. Los registros conservan su contenido original. Los tamaños y SHA-256 se registran en [`../../SHA256SUMS.txt`](../../SHA256SUMS.txt) y [`../../documentacion/MANIFIESTO_DE_PUBLICACION.csv`](../../documentacion/MANIFIESTO_DE_PUBLICACION.csv).

| Archivo | Registros | Canales sEMG | Columnas | Finalidad experimental |
|---|---:|---|---|---|
| `emg_20261124_095357.csv` | 9.740 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal etiquetado de reposo y gesto anular. |
| `emg_20261124_095444.csv` | 296.860 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_20261124_134402.csv` | 72.083 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_20261124_163514.csv` | 296.875 | `mV` | `t_ms`, `mV`, `etiqueta`, `repeticion` | Registro monocanal de reposo, gestos de dedos y puño. |
| `emg_dual_20261124_174114.csv` | 405.905 | `flexores_mV`, `extensores_mV` | `t_ms`, `flexores_mV`, `extensores_mV`, `etiqueta`, `clase_id`, `repeticion`, `fase`, `tiempo_fase_ms` | Registro simultáneo de dos canales, con etiquetas de gesto y fase experimental. |

El total es de 1.081.463 registros. Las cantidades son filas de datos, sin contar encabezados. Conserva los CSV originales sin modificar. Los analizadores aceptan esquemas de columnas distintos al protocolo D3/V3; consulta [datos y modelos](../../documentacion/DATOS_Y_MODELOS.md), ya que este protocolo no se convierte automáticamente al esquema de entrenamiento.
