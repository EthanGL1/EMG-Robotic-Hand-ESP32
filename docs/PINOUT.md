# Pin assignments by firmware version

Pin assignments below are read from the corresponding source files. They describe software configuration and do not establish the physical wiring of any particular ESP32 or AD8232 breakout.

## Versioned firmware

| Firmware | EMG OUT | LO+ channel 1/2 | LO− channel 1/2 | Servo signals (thumb, index, middle, ring, little) | BOOT | Serial |
|---|---|---|---|---|---|---|
| Mode 1 D3/V3 | GPIO34 / GPIO35 | Not read | Not read | None | — | 921600 baud |
| Mode 3 V1 original and historical | GPIO34 / GPIO35 | GPIO32 / GPIO25 | GPIO33 / GPIO26 | GPIO23 / GPIO22 / GPIO21 / GPIO19 / GPIO18 | GPIO0 | 115200 baud |
| Mode 3 V2, V3, V4, V5 | GPIO34 / GPIO35 | GPIO32 / GPIO25 | GPIO33 / GPIO27 | GPIO23 / GPIO22 / GPIO21 / GPIO19 / GPIO18 | GPIO0 | 115200 baud |

V1 uses GPIO26 for LO− channel 2. V2 through V5 use GPIO27. V5 changes angle and sensitivity parameters; it remains a separate candidate. Mode 3 sends collective hand commands, not independent finger commands.

## Legacy Windows sketches

| Sketch | EMG OUT | LO+ | LO− | Servo/LED signals | Serial |
|---|---|---|---|---|---|
| `emg_grabar` | GPIO34 / GPIO35 | Not read | Not read | None | 921600 baud, three-column line protocol |
| `emg_ad8232` | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | None | 115200 baud |
| `mano_emg_1servo` | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | One servo: GPIO23 | 115200 baud |
| `mano_emg_servos` | GPIO34 / GPIO35 | GPIO32 / GPIO18 | GPIO33 / GPIO19 | Five servos: GPIO22 / GPIO27 / GPIO26 / GPIO25 / GPIO21 | 115200 baud |
| `Mano_EMG_Original_LEDS` | GPIO34 / GPIO35 | Not read | Not read | Servos 23/22/21/19/18; LEDs 32/33/26/27/14 | 115200 baud |

## Electrical interface notes

- Each EMG analog output is assigned to ADC inputs GPIO34 and GPIO35 in the listed firmware. Confirm that the selected board exposes those pins and that the output voltage remains within its ADC input range.
- Some sketches read the AD8232 lead-off outputs; connect LO+/LO− only to the GPIOs listed for that exact version. Do not use a pin map from another version.
- The connection notes describe 3.3 V and common ground for the sensor breakouts. Confirm power, SDN behavior, lead labels, and module schematic for the exact breakout before connection.
- Supply servos from a separate source rated for their stall current. Join grounds only as required by the verified signal design. Never power servos from the ESP32 3V3 output.
- GPIO0 controls a firmware input/servo-signal behavior; it does not remove actuator power and is not an electrical emergency stop.

See [the architecture diagram](diagrams/system-architecture.md) and [known engineering limitations](KNOWN_ISSUES.md).
