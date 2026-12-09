# EMG Robotic Hand ESP32

This repository is a versioned engineering handoff for a two-channel surface electromyography (sEMG) robotic-hand prototype. It contains the recorded Mode 1 acquisition software, Mode 3 collective control versions, editable KiCad schematic sources, a selected InMoov-derived mechanical set, and evidence-bounded documentation.

This prototype is not a medical device, validated prosthesis, clinical controller, or safety certification.

## Current release

- **Mode 1:** ESP32 D3/V3 acquisition firmware and OWO Python 3.2.0 recorder. The offline suite was rerun during this repository reconciliation; its synthetic results do not establish live acquisition or physical performance. See software_emg/mode1/RESULTADOS_PRUEBAS.md and docs/ENVIRONMENT.md.
- **Mode 3:** V1 through V4 collective open/close versions and a separate V5 sensitivity candidate. V4 remains the manuscript baseline. V5 is compile-only and has no physical validation.
- **Local source reconciliation:** the supplied Windows folder contains unversioned legacy scripts/sketches and five private CSV recordings. Its code uses a different serial protocol and pin/baud combinations, so it was documented as a candidate and did not replace the versioned release. See [docs/LOCAL_SOURCE_RECONCILIATION.md](docs/LOCAL_SOURCE_RECONCILIATION.md). CSV file hashes were used only for private inventory; sample values were not decoded or published.
- **Mechanical files:** 23 binary STL files under cad_stl/STL_derecha, arranged in four top-level folders and five inventory categories. The files contain 48 geometric mesh bodies. This is a selected, incomplete set without validated fit, complete assembly, parametric CAD, STEP, 3MF, or G-code.
- **Printing:** cad_stl/PRINTING_GUIDE.md gives a cross-printer workflow and labels the local PLA profile as a starting reference. The printer, slicer, filament brand, and machine-specific profile were not supplied.
- **Electronics and materials:** hardware/bom/BOM.csv records reported, configured, required, and unknown items separately. Actual component identities and a complete cost total remain unverified.
- **KiCad:** two editable schematic variants remain under hardware/kicad_schematic. Exported diagram files are not part of this release. The text-only pin assignments and BOM are not verified wiring or a production-ready board.
- **Experimental data:** participant-level and partial EMG recordings, participant metadata, photographs, the original ZIP, the internal manuscript, and third-party PDFs are excluded. See experimental_data/README.md and docs/DATA_AND_MODELS.md.

## Start here

Read docs/PROJECT_STATUS.md, docs/ENGINEERING_PILLARS.md, docs/PINOUT.md, docs/DATA_AND_MODELS.md, docs/REPRODUCIBILITY.md, docs/LOCAL_SOURCE_RECONCILIATION.md, and docs/CONTRIBUTION_RECONCILIATION.md. For printing and assembly preparation, read cad_stl/PRINTING_GUIDE.md and cad_stl/README.md. For electronics, materials, and cost limitations, read hardware/bom/README.md.

## Modes and configured signal map

Mode 1 acquires two AD8232 channels through the ESP32 and OWO; it does not control the servos. Mode 3 is separate threshold-based firmware that sends collective open/close commands to five servo signals. The following pins are transcribed from firmware source and are **not a verified wiring diagram**:

| Function | Mode 1 D3/V3 | Mode 3 V4 |
|---|---:|---:|
| Flexor ADC / channel 1 OUT | GPIO34 | GPIO34 |
| Extensor ADC / channel 2 OUT | GPIO35 | GPIO35 |
| LO+ / LO- channel 1 | Not read | GPIO32 / GPIO33 |
| LO+ / LO- channel 2 | Not read | GPIO25 / GPIO27 |
| Thumb servo signal | None | GPIO23 |
| Index servo signal | None | GPIO22 |
| Middle servo signal | None | GPIO21 |
| Ring servo signal | None | GPIO19 |
| Little-finger servo signal | None | GPIO18 |
| Serial target | 921600 baud | 115200 baud |

For Mode 1, the local connection note reports AD8232 modules on 3.3 V and shared ESP32 ground, but exact breakout labels, SDN behavior, electrical isolation, and physical continuity remain unverified. Servo power requires a separate supply sized for the actual actuators; never power the servos from the ESP32 logic rail. The BOOT input on GPIO0 detaches PWM signals and is not a power-cut emergency stop. See docs/PINOUT.md and docs/KNOWN_ISSUES.md before bench work.

## Windows installation and execution

The recorded environment is Windows 11 x64 with Python 3.15.2. Create an isolated environment and install only the pinned direct dependencies for the supported recorder:

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r "software_emg\mode1\requirements-mode1.txt"
python "software_emg\mode1\OWO.py" --version
python "software_emg\mode1\OWO.py" --help
python "software_emg\mode1\OWO.py" --list-ports
```

`--list-ports` lists available adapters without opening one. To record, close Arduino Serial Monitor and any other serial client, then launch `python "software_emg\mode1\OWO.py"` and follow its prompts using a pseudonymous session ID. The ESP32 and its sketch must match the selected Mode 1 protocol. For a compile-only firmware check, run `powershell -ExecutionPolicy Bypass -File "firmware\compile_all.ps1"`; this does not upload firmware. Linux/macOS execution and live acquisition were not validated.

## Offline Mode 1 checks

The offline test report and direct dependency list are in software_emg/mode1. The 61 recorder tests and three manifest tests passed in this reconciliation using synthetic fixtures. They do not require a serial board and do not validate live sampling, signal quality, electrodes, hand movement, or actuation.

## Release integrity

Stage only reviewed public files before running `python tools/build_release_manifests.py` from this directory. The generator uses paths in the Git index, not a recursive scan of the working folder; ignored and untracked local files are excluded. Arbitrary CSV, JSON, archives, office documents, media, and model/data binaries are also blocked unless the path is explicitly allowlisted in the script. Inspect staged paths first so private data cannot enter the index. It regenerates `docs/PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt` from the same tracked-file inventory. The selected 23 STL hashes and mesh counts are also summarized in `cad_stl/MANIFEST.csv`.

## Safety and evidence limits

- The controller sends five servo commands collectively. It does not provide five independently controlled fingers or a trained gesture classifier.
- V4's approximately 129 ms threshold-to-final Servo.write value is derived from source timing. It is not measured sEMG-to-motion latency. A one-second refractory period can delay opening.
- The BOOT action detaches servo control signals. It does not disconnect actuator power or act as an electrical emergency stop.
- Servo power topology, common-ground continuity, isolation, electrode current limits, and stall current were not physically verified. Size and check the servo supply for the actual actuators and wiring; never power servos from ESP32 logic rails.
- No hand motion, force, torque, joint angle, repeatability, physical latency, or human-use safety result is claimed.
- Do not connect electrodes to a person or power the mechanism based on this repository alone.

## Rights and redistribution

The InMoov-derived STL assets carry the attribution and non-commercial notice documented in cad_stl/README.md and docs/THIRD_PARTY_NOTICES.md. That notice does not license the project's firmware, Python code, schematics, or other documents. InMoov endorsement is not implied. Third-party dependencies retain their own terms.

## Citation and snapshot

This documentation snapshot is dated 8 December 2026. No DOI or publication citation exists for this prototype. Sources and scope notes are in docs/REFERENCES.md.
