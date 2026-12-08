# EMG Robotic Hand ESP32

This repository is a versioned engineering handoff for a two-channel surface electromyography (sEMG) robotic-hand prototype. It contains the recorded Mode 1 acquisition software, Mode 3 collective control versions, editable KiCad schematic sources, a selected InMoov-derived mechanical set, and evidence-bounded documentation.

This prototype is not a medical device, validated prosthesis, clinical controller, or safety certification.

## Current release

- **Mode 1:** ESP32 D3/V3 acquisition firmware and OWO Python 3.2.0 recorder. Previous offline test results are recorded in software_emg/mode1/RESULTADOS_PRUEBAS.md. They do not establish live acquisition or physical performance; tests were not repeated for this mechanical documentation update.
- **Mode 3:** V1 through V4 collective open/close versions and a separate V5 sensitivity candidate. V4 remains the manuscript baseline. V5 is compile-only and has no physical validation.
- **Mechanical files:** 23 binary STL files under cad_stl/STL_derecha, arranged in four top-level folders and five inventory categories. The files contain 48 geometric mesh bodies. This is a selected, incomplete set without validated fit, complete assembly, parametric CAD, STEP, 3MF, or G-code.
- **Printing:** cad_stl/PRINTING_GUIDE.md gives a cross-printer workflow and labels the local PLA profile as a starting reference. The printer, slicer, filament brand, and machine-specific profile were not supplied.
- **Electronics and materials:** hardware/bom/BOM.csv records reported, configured, required, and unknown items separately. Actual component identities and a complete cost total remain unverified.
- **KiCad:** two editable schematic variants remain under hardware/kicad_schematic. Exported diagram files are not part of this release. The text-only pin assignments and BOM are not verified wiring or a production-ready board.
- **Experimental data:** participant-level and partial EMG recordings, participant metadata, photographs, the original ZIP, the internal manuscript, and third-party PDFs are excluded. See experimental_data/README.md and docs/DATA_AND_MODELS.md.

## Start here

Read docs/PROJECT_STATUS.md, docs/ENGINEERING_PILLARS.md, docs/PINOUT.md, docs/DATA_AND_MODELS.md, and docs/REPRODUCIBILITY.md. For printing and assembly preparation, read cad_stl/PRINTING_GUIDE.md and cad_stl/README.md. For electronics, materials, and cost limitations, read hardware/bom/README.md.

## Offline Mode 1 checks

The prior offline test report and dependency list are in software_emg/mode1. Those checks use synthetic fixtures. They do not require a serial board and do not validate live sampling, signal quality, electrodes, hand movement, or actuation.

## Release integrity

Run `python tools/build_release_manifests.py` from this directory to regenerate `docs/PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt`. The manifest records each content file's size, SHA-256, classification, and rights boundary. `SHA256SUMS.txt` covers every other file, including the manifest. The selected 23 STL hashes and mesh counts are also summarized in `cad_stl/MANIFEST.csv`.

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
