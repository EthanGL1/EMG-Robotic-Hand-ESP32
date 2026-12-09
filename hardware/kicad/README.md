# Fuentes de KiCad

Las hojas son fuentes editables heredadas; no son diseños eléctricos completos de los sketches activos del Modo 3 ni del firmware D3/V3.

| Variante | Fuente | SHA-256 | Relación verificada |
|---|---|---|---|
| Baseline con LO | `baseline/hand_control.kicad_sch` | `7C9B3740C02A50D9370E7E7D3318095371910BC564DA085CFDAC3C2FC6647B95` | Hoja histórica del controlador; incluye las etiquetas LO del baseline |
| Alternativa sin etiquetas LO | `alternate_no_lo/hand_control_no_lo.kicad_sch` | `C2B6E3F29E7B67F166E9390DCA217D015E2BEC7764F629648761B27F7D946924` | Variante textual; no añade LEDs ni documenta el pinout actual de todos los modos |
| Ajustes de proyecto | `baseline/hand_control.kicad_pro` | `969B3A1CA2541D079CA1C9ADCD73D752287C581EB466B2A1E41CA7B85F26C5A4` | Configuración KiCad asociada al baseline |

No hay hoja KiCad de Modo 1 D3/V3 ni del controlador LED. La rutina original de ciclo solo asigna los cinco pines de servo (GPIO23/22/21/19/18), sin EMG ni LO. El controlador EMG actualizado ocupa GPIO32/33/26/27/14 como salidas LED. La herramienta separada de diagnóstico AD8232 usa LO en GPIO32/33/18/19; confirma cada conexión y no combines configuraciones de sketches distintos. Faltan definir físicamente LEDs, resistencias, retornos, conectores y los circuitos del controlador actualizado.

## Revisión ERC

En KiCad CLI 10.0.7 se observaron los siguientes resultados de fuente:

| Hoja | Errores | Avisos |
|---|---:|---:|
| `baseline/hand_control.kicad_sch` | 31 | 7 |
| `alternate_no_lo/hand_control_no_lo.kicad_sch` | 39 | 9 |

Los reportes incluyen pines sin conectar/no conducidos, alimentación sin conducir y mismatch de símbolos; la variante sin LO además muestra extremos de cable sin conexión. Revisa el reporte detallado con el CLI o KiCad GUI antes de alterar cada pin/No-Connect. No se silencian errores que dependan de especificaciones/cableado ausentes. ERC no prueba continuidad, aislamiento, corrientes, seguridad ni funcionamiento.

No se incluye PCB enrutada ni diagrama exportado como si fuera diseño final. La BOM es un inventario separado del esquemático y conserva los valores desconocidos explícitamente.
