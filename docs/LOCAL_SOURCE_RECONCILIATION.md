# Reconciliación de fuentes locales

## Firmware Modo 3

La implementación seleccionada como fuente original procede de `mano abrir cerrar windows/mano abrir cerrar originalisimo/mano_abrir_cerrar/mano_abrir_cerrar.ino`. La fuente local contiene una rutina de ciclo de servos, no un controlador EMG: 903 bytes, SHA-256 `D92EA4445C63B0D4D78013A6A84B2F8A4D3D1E81056D7E66A922F4764E32EA48`. La copia en `firmware/mode3/collective_open_close_original/` coincide byte por byte.

La copia homónima que estaba activa en Git antes de esta reconciliación era un sketch de control EMG distinto, de 12 390 bytes y SHA-256 `086AAC1725D0B798AF07A6D24E1892393DE1949D6BFCF5EA687FC471480E5E05`. La diferencia se detectó mediante comparación directa; esa revisión anterior se conserva recuperable en el historial, y ya no se atribuye a la carpeta fuente local. El archivo seleccionado para el ZIP `Mano_EMG_Original_LEDS.zip` se mantiene como la única implementación Modo 3 actual que lee EMG.

El ZIP en `Downloads/Mano_EMG_Original_LEDS.zip` está íntegro y contiene un miembro: `Mano_EMG_Original_LEDS/Mano_EMG_Original_LEDS.ino`. SHA-256 del ZIP: `F065696DB87345C3984D6A6153731B6C4AFDE2C45174D493203CBDE133C61925`; SHA-256 del `.ino` fuente incluido: `D28C9C476F9070BD906665FD7EC45EDB6613674B817F6B1BDAE92EE1D356D34F`. La copia fuente bajo `mano abrir cerrar windows/Mano_EMG_Original_LEDS/` coincide byte por byte con el ZIP. El firmware activo tiene cambios acotados y su hash se registra en `firmware/CATALOGO_VERSIONES.md`.

## Software y fuentes de protocolo

Los programas recibidos en `mano abrir cerrar windows` se integraron por función. Las fuentes que no son el código activo permanecen recuperables mediante los commits previos de Git; no se duplican bajo `reference_originals/`. Las nuevas capturas del software adaptado se dirigen a `data/raw_csv/` y los resultados analíticos a `data/processed_results/`.

OWO 3.2.0 de Modo 1 no es el `OWO.py` gráfico anterior de la carpeta de origen. El punto de entrada activo es `software/mode1/OWO.py`; el programa experimental de protocolo anterior está en `software/experimental_protocols/owo_multimovement_gui.py`.

## Datos originales

Los cinco CSV se verificaron mediante tamaño y SHA-256 sin transformarlos. Los hashes, tamaños, encabezados y conteos de filas físicas están en `data/raw_csv/README.md`. No se agregaron capturas nuevas.

## Cambios estructurales

- El Modo 3 activo queda con exactamente dos sketches: la rutina local de ciclo de servos y el controlador multigesto EMG con LEDs.
- Se retiraron del árbol activo las versiones Modo 3 redundantes y las pruebas independientes de uno/cinco servos; Git mantiene el historial anterior.
- Se retiraron copias espejo de `reference_originals/` y `software/legacy_windows/`; las utilidades que siguen en uso están organizadas según su función.
- Los esquemáticos no se reetiquetaron para insinuar que representan el controlador LED o D3/V3. Sus límites y ERC están en `hardware/kicad/README.md`.
