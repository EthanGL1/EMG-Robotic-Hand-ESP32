# Results of the Mode 1 software checks

**Recorded:** 8 December 2026 · **Environment:** Windows x64, Python 3.15.2

| Check | Result | Evidence boundary |
|---|---|---|
| Python unit suite | 61/61 PASS | Synthetic serial frames and offline fixtures; no participant recording |
| `doctor.py` with installed direct requirements | PASS | Reported Python/package versions; no serial port detected; no session opened |
| Missing-dependency path | PASS | `python -S doctor.py` returned exit code 2 and displayed the requirements install command |
| OWO `--version`, `--help`, `--list-ports` | PASS | Port enumeration found no device; no serial session opened |
| Firmware compile | 7/7 PASS | Arduino CLI / ESP32 toolchain; no firmware uploaded |
| Legacy candidate compile | 5/5 PASS | Five local Arduino sketches built with the ESP32 toolchain; no firmware uploaded |

These checks do not test a connected AD8232, electrode contact, physical sample rate, analog calibration, signal quality, servos, hand motion, electrical isolation, actuator power, physical latency, or human-use safety. Linux and macOS were not tested. Use the commands in `../../docs/REPRODUCIBILITY.md` and review `../../docs/ENGINEERING_PILLARS.md` for limitations.
