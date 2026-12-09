# Datos sEMG originales

Los cinco archivos se conservan en su ruta raw y no fueron reserializados ni modificados. Los conteos son líneas físicas menos el encabezado. Tamaño y SHA-256 se calcularon sobre los bytes originales.

| Archivo | Columnas de señal | Filas de datos | Bytes | SHA-256 |
|---|---|---:|---:|---|
| `emg_20261124_095357.csv` | `mV` | 9,740 | 193,803 | `27991BEFE5FF447ACBC5B1A6561C13553AFF93F2753EDC37126D9AAB0942653A` |
| `emg_20261124_095444.csv` | `mV` | 296,860 | 6,545,703 | `D71134FF1AF40F4A5C2AA901D62031700EDC8B6BDD2F1AFE5124758479737674` |
| `emg_20261124_134402.csv` | `mV` | 72,083 | 1,492,734 | `0D0BE0281B8D46EC083B6015F1B7147411FCF3AB97C4CED0DA7E0F7F46A121A1` |
| `emg_20261124_163514.csv` | `mV` | 296,875 | 6,606,015 | `2A5A2B249C8E899F452D1D347B3B22F541298E272B0716468AE0D8BD427A9EFB` |
| `emg_dual_20261124_174114.csv` | `flexores_mV`, `extensores_mV` | 405,905 | 17,492,974 | `DE7B93FCA5152B88C1E2E8A82F15CAF69BF3FB1895B3458E7E65C0DDEC123F31` |

Los CSV mono usan `t_ms,mV,etiqueta,repeticion`. El dual usa `t_ms,flexores_mV,extensores_mV,etiqueta,clase_id,repeticion,fase,tiempo_fase_ms`. Unidades y etiquetas vienen del archivo fuente. Cada fila es muestra temporal, no persona independiente.

La publicación de este conjunto se hizo a solicitud del propietario del repositorio. No se encontró metadato de consentimiento/ética dentro del paquete, por lo que ese estado no se puede inferir de hashes o encabezados. No agregues sesiones nuevas sin autorización y revisión de privacidad.

Las salidas de adquisición futuras quedan bajo esta carpeta; el `.gitignore` mantiene no rastreados los archivos nuevos salvo inclusión explícita en el inventario de publicación. Los productos derivados van en `data/processed_results/`.
