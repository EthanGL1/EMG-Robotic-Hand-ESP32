# Troubleshooting

| Symptom | Check |
|---|---|
| Python reports a missing module | Activate the correct environment for the selected mode and install its requirements file. Mode 1 and legacy Windows tools use separate Python versions. |
| No serial port appears | Check the USB data cable, Windows device driver and Device Manager. Run `python software/mode1/OWO.py --list-ports` for Mode 1. |
| Port is busy | Close Arduino Serial Monitor, Serial Plotter and other programs using the same COM port. |
| Recorder shows protocol errors | Confirm the selected firmware matches the parser: D3/V3 at 921600 baud or the corresponding legacy line protocol. |
| Servo motion is unexpected | Remove actuator power, verify the version-specific signal map, mechanically inspect the hand, and check configured limits before re-energizing. |
| ESP32 compile fails | Verify the Arduino CLI target, ESP32 platform and ESP32Servo version in `docs/ENVIRONMENT.md`. |
| KiCad reports errors | Open the exact schematic and run ERC in KiCad. Review each current message against that version; older reports are not a substitute for a current check. |
| Analysis script cannot find a CSV | Run from the repository root and pass the input explicitly from `data/raw_csv/`. |

No serial monitor, acquisition program or plotting script should open the same port at the same time. Follow the wiring and power limits for the exact hardware before connecting sensors or servos.
