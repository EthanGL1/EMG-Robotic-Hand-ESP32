# EMG Robotic Hand ESP32

This repository contains a versioned engineering handoff for a two-channel surface electromyography (sEMG) robotic-hand project. It combines Mode 1 signal acquisition and Mode 3 collective hand control, a public set of upstream InMoov STL parts, the project KiCad schematic variants, and evidence-bounded engineering documentation.

The repository documents a prototype. It is not a medical device, a validated prosthesis, a clinical controller, or a safety certification.

## Current scope

- **Mode 1 acquisition:** ESP32 D3/V3 firmware and the OWO Python 3.2.0 recorder. The included suite passed 61/61 synthetic/offline software tests. The serial port is selected at runtime. A connected acquisition was not independently verified in this release.
- **Mode 3 control:** the versioned collective open/close sketches V1 through V4, plus a separate V5 sensitivity candidate. V4 is the manuscript baseline. V5 was compile-checked only and does not replace V4.
- **Mechanical files:** seven right-hand STL meshes from the InMoov Hand i2 family are under `cad_stl/`. They are attributed to Gael Langevin / InMoov and carry the upstream CC BY-NC 3.0 terms. This is an incomplete set; it contains no parametric CAD, validated assembly, or project print profile.
- **Electronics:** two KiCad schematic variants and a high-resolution render are under `hardware/`. They are design records, not an electrically validated or production-ready board. The source audit recorded 31 ERC errors and 7 warnings; the available PCB file was only 79 bytes and is not included.
- **Experimental data:** participant-level recordings and partial recordings are not included. See `experimental_data/README.md` and `docs/DATA_AND_MODELS.md`.

## Start here

Read [Project status](docs/PROJECT_STATUS.md), [Engineering pillars and evidence](docs/ENGINEERING_PILLARS.md), [Pin assignments](docs/PINOUT.md), [Data and model availability](docs/DATA_AND_MODELS.md), and [Reproducibility](docs/REPRODUCIBILITY.md).

The image below is the exported KiCad schematic, not a wiring or safety approval. For legibility, open the SVG directly.

![KiCad schematic export; ERC issues remain unresolved](hardware/diagrams/schematic_overview.png)

## Run the offline Mode 1 checks

From the repository root, with a supported Python installation and dependencies in `software_emg/mode1/requirements-mode1.txt`:

```powershell
python -m pip install -r "software_emg/mode1/requirements-mode1.txt"
python "software_emg/mode1/doctor.py"
python "software_emg/mode1/OWO.py" --version
python -B -m unittest discover -s "software_emg/mode1/grabacion_emg_v3/tests" -p "test_grabador_emg_v3.py" -v
```

The test suite uses synthetic fixtures. It does not require a serial board and does not validate live sampling, signal quality, electrodes, or hand actuation. See the mode-specific guide before connecting hardware.

## Safety and evidence limits

- The software sends five servo commands collectively; it does not provide independently controlled fingers or a trained gesture classifier.
- V4's approximately 129 ms threshold-to-final-`Servo.write` value is derived from source timing. It is not a measured sEMG-to-motion latency. A one-second refractory period can delay opening.
- The BOOT action detaches servo control signals. It does not disconnect actuator power and is not an electrical emergency stop.
- Actual servo supply topology, common-ground continuity, isolation, electrode current limits, and stall current were not verified. Use a dedicated, appropriately rated servo supply; never power servos from the ESP32 USB, 5 V, or 3.3 V logic rail.
- No hand motion, force, torque, joint angle, repeatability, physical latency, or human-use safety result is claimed.
- Do not attach electrodes to a person or energize the mechanism based on this repository alone.

## Rights and redistribution

The InMoov meshes retain their upstream attribution and non-commercial terms; see [`cad_stl/README.md`](cad_stl/README.md). No blanket license is provided for project firmware, Python code, schematics, or documentation. Their presence in this repository follows the project owner's explicit publication request; that does not grant a general reuse license or extend the InMoov license to other files. Third-party dependencies retain their own licenses.

## Citation and version

This documentation snapshot was prepared on 8 December 2026. There is no DOI or publication citation for this prototype. Bibliographic sources and scope notes are in [`docs/REFERENCES.md`](docs/REFERENCES.md).
