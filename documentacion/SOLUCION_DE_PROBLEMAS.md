# Diagnóstico

| Síntoma | Revisión |
|---|---|
| No aparece puerto serial | Comprueba cable de datos, driver y Administrador de dispositivos; ejecuta `software/modo_1/OWO.py --list-ports`. La enumeración no abre el puerto. |
| Puerto ocupado | Cierra Monitor Serie, Plotter y otras aplicaciones antes de ejecutar solo un cliente. |
| Error de parser D3 | Confirma firmware Modo 1 D3/V3 y baudios 921600; no uses el monitor de diagnóstico ni el firmware de texto numérico. |
| Faltan módulos Python | Activa el entorno correspondiente e instala `software/dependencias/modo_1.txt` o `analisis_investigacion.txt`. Ejecuta `pip check` en el mismo intérprete. |
| Falla la dependencia `revisar_calidad` | Asegura que existe `software/procesamiento_senales/` y están instaladas las dependencias del entorno de análisis; el script informa si la comprobación opcional no se cargó. |
| Modelo no encuentra CSV | Pasa la ruta completa o relativa de un CSV con un esquema admitido; búsqueda automática solo usa `datos/datos_originales/emg_*.csv`. |
| Resultados aparecen junto a código | Actualiza la versión del script; los activos importan `software/project_paths.py`. Los datos derivados deben ir en `datos/resultados/`. |
| LED/servo se comporta distinto de lo esperado | Comprueba documentacion/ASIGNACION_DE_PINES.md: el controlador multigesto usa ánodos LED a GPIO y cátodos a GND común, activos en HIGH según lo reportado. Verifica el tipo y la limitación interna de corriente de los LED antes de energizar; la rutina de ciclo ordena 0°/180°. |
| Compilación ESP32 falla | Verifica FQBN, plataforma ESP32, ESP32Servo y el nombre de carpeta/`.ino`; `compile_all.ps1` compila cinco sketches y no los carga. |
| KiCad informa problemas eléctricos | Abre la hoja vigente y revisa cada conexión; ERC no valida cableado, seguridad ni movimiento físico. |

No diagnostiques movimiento con la mano puesta ni electrodos conectados sin revisión de seguridad independiente. Desconecta físicamente la alimentación antes de intervenir el montaje.
