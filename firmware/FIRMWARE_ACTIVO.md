# Firmware activo

Los hashes identifican los sketches de adquisición/control y el candidato experimental publicados. Compilar no equivale a programar ni validar el hardware.

| Modo | Propósito | Sketch | SHA-256 | Compatibilidad y estado |
|---|---|---|---|---|
| Modo 1 | Adquisición primaria | `modo_1/emg_grabar_v3/emg_grabar_v3.ino` | `36A4D3E2FDB2641807E8A18AC8CF8E91E3C6237D14D9F149614E033738DB641E` | D3/V3, objetivo pareado de 1 kHz y 921600 baud; tasa física no medida |
| Modo 1 | Diagnóstico AD8232 | `modo_1/emg_ad8232_diagnostic/emg_ad8232_diagnostic.ino` | `B762B8BE77AACB7DDE1E9F370AD77C390766E18CFC230929523AD9B08A53A092` | Lectura de OUT/LO de dos canales para monitor serial; sin control de servos |
| Modo 1 | Captura de protocolo numérico | `modo_1/emg_grabar_text_protocol/emg_grabar_text_protocol.ino` | `B87BA80C47D4067415960DE6F584F9705FEB9F6EEA703D00A13D0E63B31B4E2F` | 921600 baud; texto numérico para utilidades de captura compatibles |
| Modo 3 | Ciclo colectivo de servos | `modo_3/apertura_cierre_original/apertura_cierre_original.ino` | `D92EA4445C63B0D4D78013A6A84B2F8A4D3D1E81056D7E66A922F4764E32EA48` | Alterna cinco servos con pausas de 3 s; no lee EMG/LO |
| Modo 3 | Controlador multigesto con LEDs | `modo_3/control_multigesto/control_multigesto.ino` | `F022AE4544CBFD35CDBD0A319436CFBE6C7B0FCBD8D57AAF551CA686DEDBC920` | Interlock de 20 decisiones consecutivas de reposo antes de `Servo.attach()`; LEDs activos en HIGH según conexión reportada |
| Modo 3 | Control adaptativo EMG experimental | `modo_3/control_adaptativo_emg/control_adaptativo_emg.ino` | `C3749FE148165613F053CAFC000950135FF0E181A1C20E9B5DC3DDA4ECBCE0A9` | Alternativa de banco no validada físicamente; LO desactivado por conflicto GPIO32/33/26 con LED, sin indicadores LED propios |

Modo 1 incluye además la herramienta de diagnóstico AD8232, que lee OUT/LO y transmite a 115200 baud. Para correspondencia de señales, consulta [el mapa de pines](../documentacion/ASIGNACION_DE_PINES.md). Los hashes identifican el contenido de cada sketch listado; en el candidato solo se hashea el `.ino`, no su cabecera.
