# User guide

## Mode 1 acquisition

Use the matching Mode 1 D3/V3 firmware and the OWO Python 3.2.0 entry point. Install the direct dependencies with the command in `REPRODUCIBILITY.md`, run `software_emg/mode1/doctor.py` for a non-invasive environment/port check, then run `software_emg/mode1/OWO.py`. With no `--port` argument, the application discovers serial adapters at runtime, chooses a single recognized adapter, asks when more than one is available, and exits with a clear status if none is found. `--help`, `--version`, and `--list-ports` do not open a recording session. Close any other serial monitor before acquisition.

The recorder uses pseudonymous participant IDs and writes new session files without overwriting an existing session. Its test fixtures are synthetic. Physical electrodes, channel polarity, wiring, sample rate, and electrical safety are not verified by these commands.

## Mode 3 firmware

Use `firmware/CATALOGO_VERSIONES.md` to choose an exact version and read its adjacent `VERSION.md`. V1 copies are different historical sources. V4 is the manuscript baseline. V5 is a compile-only candidate. `firmware/compile_all.ps1` compiles the seven sketches; it does not upload firmware. No sketch is a validated emergency stop or substitute for disconnecting actuator power.

Do not infer a safe servo power supply, mechanical setup, or electrode isolation from a pin map or schematic. See `PINOUT.md`, `ENGINEERING_PILLARS.md`, and `THIRD_PARTY_NOTICES.md` before any hardware reuse.
