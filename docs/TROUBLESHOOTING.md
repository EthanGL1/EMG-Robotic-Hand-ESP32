# Diagnóstico

| Síntoma | Revisión |
|---|---|
| No aparece puerto serial | Comprueba cable de datos, driver y Administrador de dispositivos; ejecuta `software/mode1/OWO.py --list-ports`. La enumeración no abre el puerto. |
| Puerto ocupado | Cierra Monitor Serie, Plotter y otras aplicaciones antes de ejecutar solo un cliente. |
| Error de parser D3 | Confirma firmware Modo 1 D3/V3 y baudios 921600; no uses el monitor de diagnóstico o protocolo numérico anterior. |
| Faltan módulos Python | Activa el entorno correspondiente e instala `software/requirements/mode1.txt` o `legacy-research.txt`. Ejecuta `pip check` en el mismo intérprete. |
| Falla la dependencia `revisar_calidad` | Asegura que existe `software/signal_processing/` y están instaladas las dependencias del entorno de análisis; el script informa si la comprobación opcional no se cargó. |
| Modelo no encuentra CSV | Pasa ruta completa/relativa a un CSV del esquema anterior esperado; búsqueda automática solo usa `data/raw_csv/emg_*.csv`. |
| Resultados aparecen junto a código | Actualiza la versión del script; los activos importan `software/project_paths.py`. Los datos derivados deben ir en `data/processed_results/`. |
| LED/servo se comporta distinto por versión | Comprueba `docs/PINOUT.md`: la rutina original no lee EMG y ordena 0°/180°; el controlador actualizado usa GPIO34/35 para EMG y GPIO32/33/26/27/14 para LEDs. Retira potencia antes de inspección. |
| Compilación ESP32 falla | Verifica FQBN, plataforma ESP32, ESP32Servo y el nombre de carpeta/`.ino`; `compile_all.ps1` compila cinco sketches y no los carga. |
| ERC encuentra errores | Abre exactamente la hoja y revisa el reporte de esa variante. Conteos actuales figuran en `hardware/kicad/README.md`; no copies etiquetas o pinout de otro sketch para ocultar avisos. |

El BOOT y `Servo.detach()` no cortan alimentación de actuadores. No diagnostiques movimiento con la mano puesta ni electrodos conectados sin revisión de seguridad independiente.
