# Pin assignments

**Status:** software-configured pins transcribed from source code. This is not a validated wiring table. The KiCad schematic has unresolved ERC findings and physical continuity was not checked.

## Mode 1: acquisition firmware D3/V3

| Function | ESP32 pin | Notes |
|---|---:|---|
| Flexor-channel ADC input | GPIO34 | AD8232 OUT is the configured input. |
| Extensor-channel ADC input | GPIO35 | AD8232 OUT is the configured input. |
| Serial data | USB/UART | D3/V3 firmware target is 921600 baud. |
| Servos | None | Acquisition-only firmware. |
| LO+/LO- | None | Acquisition-only firmware does not read these pins. |

The code configures 12-bit ADC conversion and a target 1 kHz paired frame rate; the actual rate, channel skew, analog scaling, and data loss require measurement.

The latest project wiring note records two AD8232 breakouts powered from 3.3 V and common ESP32 ground, with each OUT assigned to its ADC input above. It lists two three-lead sets for six electrode positions, but does not identify the actual module or lead connector. It says LO+/LO− are unused; SDN may be left open only when a pull-up is confirmed on the exact breakout, otherwise it must be held high as that module specifies. These are recorded connection intentions, not a checked wiring harness. Confirm labels and datasheets for the exact board and breakout. This text replaces a rendered connection diagram; it does not establish electrical safety or authorize connection to a person.

## Mode 3: hand-control firmware V4

| Function | ESP32 pin | Notes |
|---|---:|---|
| EMG channel 1 | GPIO34 | Configured ADC input. |
| EMG channel 2 | GPIO35 | Configured ADC input. |
| LO+ channel 1 | GPIO32 | Configured digital input; physical connection unverified. |
| LO- channel 1 | GPIO33 | Configured digital input; physical connection unverified. |
| LO+ channel 2 | GPIO25 | Configured digital input; physical connection unverified. |
| LO- channel 2 | GPIO27 | Configured digital input; physical connection unverified. |
| Thumb servo signal | GPIO23 | Software assignment. |
| Index servo signal | GPIO22 | Software assignment. |
| Middle servo signal | GPIO21 | Software assignment. |
| Ring servo signal | GPIO19 | Software assignment. |
| Little-finger servo signal | GPIO18 | Software assignment. |
| BOOT input | GPIO0 | Toggles servo signal attach/detach; not a power-cut E-stop. |
| Serial diagnostics | USB/UART | V4 target is 115200 baud. |

Mode 1 and Mode 3 are different firmware modes. Do not combine the pin tables or assume the schematic proves the wiring. Servo power must use a separate, appropriately rated supply and must not be taken from ESP32 logic rails.


