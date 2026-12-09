# Checkpoint 29 — reconciliación de firmware, software y publicación

**Corte:** 8 de diciembre de 2026 · **Rama:** `chore/repository-reconciliation-20261208` · **Commit base:** `2936ed0d1b4000f90744262fc04abe9a587568ee`

## Estado de la revisión

La estructura activa queda reducida a cinco sketches Arduino: el firmware D3/V3 y dos utilidades del Modo 1, más los dos controladores seleccionados del Modo 3. Se movieron programas Python a carpetas por función, se centralizaron las rutas de datos y se actualizaron las guías para que el árbol del repositorio sea la fuente operativa.

| Componente | Versión activa | Alcance comprobado |
|---|---|---|
| Adquisición Modo 1 | Firmware D3/V3 + OWO 3.2.0 | Parser, exportación y opciones CLI bajo datos sintéticos |
| Modo 3 original: ciclo de servos | `collective_open_close_original` | Copia exacta del archivo local; alterna cinco servos entre 0° y 180°; sin entrada EMG |
| Control Modo 3 actualizado | `multigesture_led_controller` | Basado en el sketch fuente del ZIP, correcciones estáticas de interlock, LEDs y selección de calibración; compilación ESP32 |
| Software auxiliar | Procesamiento, calidad, protocolos experimentales y modelo offline | Rutas de entrada/salida centralizadas; no ejecutado sobre datos personales nuevos |
| STL | 23 mallas seleccionadas | Manifiesto geométrico verificado; impresión y ajuste mecánico sin validar |
| KiCad | Dos esquemáticos existentes | ERC ejecutado; quedan violaciones registradas abajo |

## Integridad de datos y procedencia

- Los cinco CSV versionados permanecen byte por byte iguales a las grabaciones de entrada identificadas en `data/raw_csv/README.md`; no se incorporaron capturas nuevas.
- La fuente local original de ciclo se mantiene byte por byte con SHA-256 `D92EA4445C63B0D4D78013A6A84B2F8A4D3D1E81056D7E66A922F4764E32EA48`. Este sketch no lee EMG, LO ni botón de parada.
- El controlador EMG de 12 390 bytes que antes se encontraba activo en la rama era otro archivo homónimo; no coincidía con la fuente local y ahora solo es recuperable desde el historial Git.
- El ZIP fuente `Mano_EMG_Original_LEDS.zip` se conserva fuera del árbol del repositorio, sin modificaciones. SHA-256 del ZIP: `F065696DB87345C3984D6A6153731B6C4AFDE2C45174D493203CBDE133C61925`. SHA-256 del sketch fuente dentro del ZIP: `D28C9C476F9070BD906665FD7EC45EDB6613674B817F6B1BDAE92EE1D356D34F`.
- El firmware multigesto publicado incluye correcciones documentadas; su SHA-256 activo es `ACD37EB52CA19046AD59D1FA261AE743233DFD5E291A5C6068C1469A0E3F8F93`.
- Las versiones retiradas se pueden recuperar desde el historial Git; no permanecen copias redundantes en el árbol activo.
- `contexto/` de la carpeta de trabajo externa al repositorio no se modificó.

## Verificaciones

| Verificación | Resultado |
|---|---|
| Suite Modo 1 | PASS — 61/61 pruebas sintéticas y offline |
| Pruebas de herramientas | PASS — 9/9 |
| Sintaxis AST Python | PASS — 15/15 archivos del proyecto, sin entornos virtuales |
| Compilación ESP32 | PASS — 5/5 sketches activos; no se cargó firmware |
| OWO `--version`, `--help`, `--list-ports` y diagnóstico | PASS — versión 3.2.0; no se detectó ni abrió un puerto serial |
| `pip check` Python base, entorno `.venv-mode1` y entorno de análisis Python 3.12.16 | PASS — sin requisitos rotos; análisis validado con 29 dependencias fijadas |
| Verificador STL | PASS — 23 archivos, 48 cuerpos, 449 048 triángulos y 22 454 332 bytes |
| Consistencia estructural de BOM | PASS — 18 filas de componentes, 10 columnas; copia de `docs/BOM.csv` idéntica a `hardware/bom/BOM.csv` |
| ERC KiCad, esquema base | FAIL — 31 errores y 7 advertencias (38 violaciones) |
| ERC KiCad, variante sin LO | FAIL — 39 errores y 9 advertencias (48 violaciones) |
| Adquisición física, servos, impresión y validación mecánica | NOT RUN — requiere el equipo físico |

La compilación prueba construcción con el core ESP32 disponible; no acredita carga, temporización real, calidad de señal ni movimiento. Las violaciones ERC se mantienen visibles y requieren revisar circuitos, pines, alimentación y símbolos antes de construir hardware. El ciclo original usa extremos angulares 0°/180° que podrían alcanzar topes; no debe probarse con una mano montada/alimentada sin verificar límites mecánicos.

## Publicación

La rama continúa asociada al PR #1 hacia `main`. La publicación debe quedar como revisión abierta y no fusionada. El identificador definitivo se consulta en el head del PR después del push. El manifiesto de publicación y `SHA256SUMS.txt` se generan desde el índice Git actualizado y deben coincidir con el árbol publicado.
