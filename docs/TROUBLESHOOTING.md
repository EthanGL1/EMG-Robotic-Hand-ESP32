# Troubleshooting

| Symptom | Supported check | Interpretation |
|---|---|---|
| No serial device appears | Run `python software_emg/mode1/OWO.py --list-ports`; inspect adapter, cable, driver and host enumeration | This command lists detected ports and does not open one. No device was connected during this closeout. |
| Port is busy | Close Arduino Serial Monitor and other terminal/recorder sessions, then retry | Only one serial client can hold a port. This migration did not test acquisition on a connected board. |
| CLI starts with a missing package error | Run `python software_emg/mode1/doctor.py`, activate the intended Python environment, and install `requirements-mode1.txt` | The preflight reports missing direct packages without opening serial; only the recorded Windows/Python environment is validated here. |
| Firmware compile fails | Read the complete `arduino-cli` output and confirm the ESP32 board platform/library versions | A compile result says nothing about upload, pins, safety, or motion. |
| KiCad ERC issues appear | Run ERC on the exact editable schematic with a recorded KiCad version, save the full report, then review the source before changing wiring | A historical audit of the baseline recorded 31 errors and 7 warnings; this reconciliation did not rerun KiCad. Findings must not be dismissed without circuit-level evidence. |

No hardware-specific error traceback was available for this migration. User-reported successful operation with the serial device connected remains a report, not an independently repeated result. The reviewed local source bundle uses a different line-oriented protocol from D3/V3; see docs/LOCAL_SOURCE_RECONCILIATION.md before swapping any firmware or recorder.
