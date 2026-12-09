# Software and serial protocol modes

## Versioned Mode 1

`software/mode1/OWO.py` is the recorder for the ESP32 D3/V3 firmware in `firmware/mode1/`. The firmware reads the two configured analog channels on GPIO34 and GPIO35 and emits sequenced D3/V3 frames at 921600 baud. The recorder supports the D3/V3 framing and an explicit legacy three-column line input. It does not control the servos.

## Versioned Mode 3

Mode 3 sketches in `firmware/mode3/` read threshold features from GPIO34 and GPIO35 and drive five servo outputs as one collective action. They use serial diagnostics at 115200 baud. The V1 copies use GPIO26 for lead-off channel 2; V2 through V5 use GPIO27. The exact mapping is in `PINOUT.md`.

## Legacy Windows files

Python tools under `software/legacy_windows/` and matching sketches under `firmware/legacy_candidates/` preserve earlier line-oriented and control variants. The sketches differ in serial baud, lead-off wiring and servo pin assignments. Use matching firmware and Python versions together. Their source copies are in `reference_originals/windows_source_2026-12-08/`.

Do not combine the D3/V3 921600-baud protocol with a text diagnostic sketch or a different pin map. A serial monitor and recorder cannot own the same COM port simultaneously.
