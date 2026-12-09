# Fuentes de KiCad

El árbol activo contiene un proyecto editable reciente del controlador Modo 3 multigesto. Las hojas KiCad anteriores se retiraron de este árbol; sus blobs siguen recuperables desde Git. Ninguna fuente equivale a un diseño fabricable ni a validación eléctrica.

| Alcance | Archivo | Procedencia y relación |
|---|---|---|
| Modo 3 multigesto actual | current_multigesture/esquematico de la mano.kicad_sch | Copia byte a byte de la hoja local recibida el 9 de diciembre de 2026. SHA-256 de entrada y copia versionada: 714E744926506725A23F4C184B53D8C454C9A674C75A012F871ED7ABA6D7CED3. |
| Ajustes del proyecto actual | current_multigesture/esquematico de la mano.kicad_pro | Copia sin cambios; SHA-256 0A286811933E5B6E081E85A9502E0ACD5AA9F1A4A2FF419069D63491AA257812. |
| Render de referencia del proyecto actual | current_multigesture/esquematico_de_la_mano.pdf | Copia byte a byte del PDF que acompaña a la hoja recibida; SHA-256 `6309C0CECBDFCF1B60ECBDAC7F9C3491518B944C6C9A092CBE887C800F611750`. Es una vista de lectura, no la fuente editable. |
| Baseline histórica retirada | `hardware/kicad/baseline/hand_control.kicad_sch` | SHA-256 `7C9B3740C02A50D9370E7E7D3318095371910BC564DA085CFDAC3C2FC6647B95`. Sus etiquetas globales incluyen OUT_FLX/OUT_EXT, FLX_LO+/− y EXT_LO+/−, servos GPIO18/19/21/22/23, GND_COMUN, 3V3 y 5V. Ya no está en el árbol activo. |
| Proyecto de la baseline retirado | `hardware/kicad/baseline/hand_control.kicad_pro` | SHA-256 `969B3A1CA2541D079CA1C9ADCD73D752287C581EB466B2A1E41CA7B85F26C5A4`. Archivo de proyecto histórico, no configura la hoja activa. |
| Alternativa histórica retirada sin LO | `hardware/kicad/alternate_no_lo/hand_control_no_lo.kicad_sch` | SHA-256 `C2B6E3F29E7B67F166E9390DCA217D015E2BEC7764F629648761B27F7D946924`. Sus etiquetas omiten las cuatro señales FLX_LO/EXT_LO de la baseline; ya no está en el árbol activo. |

Los tres archivos retirados continúan en el commit anterior a la consolidación `1c4d2f5b1e874b439b95e684389cd0a9bb2f3b9c`. Para recuperar una copia y verificar sus bytes:

```powershell
git show 1c4d2f5b1e874b439b95e684389cd0a9bb2f3b9c:hardware/kicad/baseline/hand_control.kicad_pro
git show 1c4d2f5b1e874b439b95e684389cd0a9bb2f3b9c:hardware/kicad/baseline/hand_control.kicad_sch
git show 1c4d2f5b1e874b439b95e684389cd0a9bb2f3b9c:hardware/kicad/alternate_no_lo/hand_control_no_lo.kicad_sch
```

Las hojas históricas no son dependencias del proyecto actual ni referencias de cableado vigente. El firmware Modo 1 de diagnóstico y el Modo 3 multigesto usan procesos distintos; las etiquetas históricas no deben combinarse con el esquema actual.

## Correspondencia con el firmware

La hoja actual representa el controlador Modo 3 multigesto: EMG flexor OUT a GPIO34 y extensor OUT a GPIO35; servos pulgar/índice/medio/anular/meñique a GPIO23/22/21/19/18; botón a GPIO0 y GND. Los ánodos de los cinco LED van a GPIO32/33/26/27/14 y los cátodos a GND común; el firmware activa cada salida en HIGH. Los colores reportados son verde reposo, azul puño, rojo relajar/abrir, blanco medio y amarillo pulgar. La copia versionada coincide byte a byte con la hoja local de entrada.

La hoja fuente recibida ya etiqueta GPIO14 como DEDOPULGAR. El esquemático y el firmware conservan la polaridad mostrada en la hoja: ánodo a GPIO y cátodo a GND común. La netlist separa el LED amarillo del pulgar de OUT_EXT. El PDF es el render recibido junto con la versión actual de la hoja; el archivo `.kicad_sch` sigue siendo la fuente editable. Esta hoja corresponde al controlador Modo 3 y no representa la comunicación serie D3/V3 del PC.

## Límites de diseño y verificación

El usuario reporta que los LED están conectados entre GPIO y GND común, sin resistencias externas de 330 ohmios. No se identificó el modelo de LED ni se comprobó si cada módulo integra limitación de corriente. Si son diodos LED desnudos, no los conectes ni energices así: hace falta limitar la corriente según las características reales del componente y los límites del ESP32. No se ha seleccionado ni inferido un valor.

ERC todavía señala pines sin conexión, alimentación sin fuente/driver completamente identificados, discrepancias de símbolos de conectores y extremos abiertos asociados a señales LO/SND no usadas. No se añadieron supresiones ni banderas para ocultar las violaciones. ERC no verifica continuidad física, corrientes, aislamiento, seguridad ni movimiento.

La fuente para los servos está representada como 5 V; su modelo, protección y corriente no están definidos. No hay hojas dedicadas para D3/V3 o el ciclo original de servos, y no se incluye PCB enrutada. El controlador no se ha probado en placa. Consulta PINOUT.md y hardware/bom/README.md antes de cualquier montaje.

## Registro de ERC — 2026-12-09

La hoja actual se verificó con KiCad CLI 10.0.7 usando severidad completa. El resultado contiene 44 infracciones: 33 errores (27 `pin_not_connected`, 3 `pin_not_driven`, 3 `power_pin_not_driven`) y 11 advertencias (7 `lib_symbol_mismatch`, 4 `unconnected_wire_endpoint`). El informe enumera cuatro categorías ignoradas: `single_global_label`, `four_way_junction`, `simulation_model_issue` y `footprint_filter`. Por tanto, el ERC no está limpio. Parte de los pines abiertos corresponden a LO+/LO− y SND en ambos conectores de sensor; los avisos de símbolo y extremos abiertos también requieren revisión antes de fabricar.

Este recuento corresponde al informe fechado 2026-12-09; no se ejecutó un ERC nuevo durante esta consolidación porque `kicad-cli` no está disponible en el entorno de trabajo actual. La hoja editable vigente no se modificó.

No existe un `.kicad_pcb` en el repositorio. La hoja fuente local acompaña un archivo PCB vacío de 79 bytes, sin geometría ni pistas; no se generó un resultado DRC válido. El PDF publicado coincide por bytes con el PDF que acompañó la fuente, pero esa igualdad no valida que se haya renderizado desde la hoja en la misma versión. El informe JSON reproducible se conserva en la auditoría privada del corte 2026-12-09; no se publica como artefacto de ejecución.
