# Catálogo de firmware mantenido

Los hashes corresponden a las fuentes activas publicadas. Compilar no equivale a programar ni validar el hardware.

| Modo | Propósito | Sketch | SHA-256 | Compatibilidad y estado |
|---|---|---|---|---|
| Modo 1 | Adquisición primaria | `mode1/emg_grabar_v3/emg_grabar_v3.ino` | `36A4D3E2FDB2641807E8A18AC8CF8E91E3C6237D14D9F149614E033738DB641E` | D3/V3, objetivo pareado de 1 kHz y 921600 baud; tasa física no medida |
| Modo 1 | Diagnóstico AD8232 | `mode1/emg_ad8232_diagnostic/emg_ad8232_diagnostic.ino` | `B762B8BE77AACB7DDE1E9F370AD77C390766E18CFC230929523AD9B08A53A092` | Lectura de OUT/LO de dos canales para monitor serial; sin control de servos |
| Modo 1 | Captura de protocolo numérico | `mode1/emg_grabar_text_protocol/emg_grabar_text_protocol.ino` | `B87BA80C47D4067415960DE6F584F9705FEB9F6EEA703D00A13D0E63B31B4E2F` | 921600 baud; fuente de texto compatible con herramientas experimentales previas |
| Modo 3 | Ciclo colectivo original de servos | `mode3/collective_open_close_original/collective_open_close_original.ino` | `D92EA4445C63B0D4D78013A6A84B2F8A4D3D1E81056D7E66A922F4764E32EA48` | Copia exacta de la fuente local seleccionada; alterna cinco servos con pausas de 3 s; no lee EMG/LO |
| Modo 3 | Controlador vigente multigesto con LEDs | `mode3/multigesture_led_controller/multigesture_led_controller.ino` | `F022AE4544CBFD35CDBD0A319436CFBE6C7B0FCBD8D57AAF551CA686DEDBC920` | Derivado del único sketch del ZIP. Hash fuente original `D28C9C476F9070BD906665FD7EC45EDB6613674B817F6B1BDAE92EE1D356D34F`; ZIP `F065696DB87345C3984D6A6153731B6C4AFDE2C45174D493203CBDE133C61925`. Conserva el interlock y la selección interna; `Servo.attach()` ocurre después de 20 decisiones consecutivas de reposo. Salidas LED activas en HIGH con ánodos a GPIO y cátodos a GND común, según lo reportado. No valida limitación de corriente ni conexión física. |

## Recuperación del historial

Las versiones Modo 3 V1 histórica, V2, V3-latencia, V4 y V5 candidato, las dos pruebas servo-only y las copias fuente se retiraron del árbol activo según la reconciliación. Son recuperables en la historia de Git anterior a esta consolidación; no se distribuyen como una segunda carpeta de versiones. Los resultados científicos asociados a V4 siguen atribuidos a su firmware/commit original y no al controlador actualizado; consulta `../docs/HISTORICAL_VERSION_TRACEABILITY.md`.

Las utilidades Modo 1 conservadas usan protocolos distintos. `emg_grabar_v3`/OWO 3.2.0 usan D3/V3 a 921600 baud; el monitor de salida analógica y `emg_grabar_text_protocol` son herramientas auxiliares, no sustitutos del grabador D3/V3.
