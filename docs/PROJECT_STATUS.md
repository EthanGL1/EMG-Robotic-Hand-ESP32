# Project status

## Software versions

| Mode | Version | Role |
|---|---|---|
| Mode 1 | ESP32 D3/V3 | Two-channel acquisition at a configured 1 kHz target and 921600 baud; no servo control |
| Mode 1 | OWO Python 3.2.0 | Recorder and display for D3/V3 frames |
| Mode 3 | V1–V4 | Historical collective hand controllers; V4 is the reference implementation |
| Mode 3 | V5 | Sensitivity/angle candidate, kept separate from V4 |
| Legacy Windows | Five Arduino sketches and five Python tools | Source variants retained under `firmware/legacy_candidates/` and `software/legacy_windows/` |

## Hardware and mechanical files

- The KiCad directory contains two editable schematic variants; a production PCB layout is not included.
- The mechanical package contains 23 selected InMoov-derived STL meshes. It is an incomplete set without verified assembly fit, parametric CAD, STEP, 3MF, or G-code.
- The BOM records known, reported, required, and unspecified electronics and materials.
- Five raw sEMG CSV recordings are included under `data/raw_csv/`. No processed performance results or trained classifier weights are included.

## Engineering limits

Firmware compilation and offline software behavior do not establish live acquisition, physical wiring, electrical isolation, servo power capacity, physical latency, mechanical fit, or human-use safety. The configured connections are listed in `PINOUT.md`; measure and verify the actual hardware before use.
