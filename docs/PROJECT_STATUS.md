# Project status

**Snapshot:** 8 December 2026. **Repository scope:** versioned software source, KiCad schematic records, seven upstream InMoov STL meshes, and engineering documentation. **Validation status:** software checks are separate from physical and scientific validation.

## Version map

| Mode | Version | Role | Evidence status |
|---|---|---|---|
| Mode 1 | D3/V3 firmware | Two-channel acquisition protocol; no servo control | Source/build records exist; target 1 kHz and live acquisition were not measured in this migration. |
| Mode 1 | OWO Python 3.2.0 | GUI recorder for serial D3 frames | 61/61 synthetic/offline tests passed for Windows/Python 3.15.2; no connected port was available during closeout. |
| Mode 3 | V1, V2, V3 | Historical collective controllers | Preserved as distinct sources; physical operation not established. The two V1 copies differ and are labeled separately. |
| Mode 3 | V4 | Baseline used in the internal manuscript | Static review and prior compile/test records exist; it was not uploaded or physically exercised in this closeout. |
| Mode 3 | V5 | Separate sensitivity/angle candidate | Compile-only. It is not the manuscript baseline and has no physical/mechanical validation. |

The controller sends five servo outputs as a collective open/close action. Five outputs do not demonstrate five independently controlled fingers. No trained gesture model is included; OWO's model_prediction field is not an inference result.

## Engineering artifact status

- Seven STL files correspond by name to parts listed on the official InMoov 2020 hand page. The local preparation note reports that these were selected without modification from a user-provided archive. No upstream byte-for-byte comparison was performed. They are attributed to InMoov, carry the upstream CC BY-NC 3.0 terms, and are not presented as original project geometry.
- No parametric CAD or slicer project was found. The right-hand mesh set is incomplete and fit with the local SG90N is not verified.
- The KiCad folder contained two schematic variants and one project file. The included export is a source-derived schematic image. The audit reported 31 ERC errors and 7 warnings. The 79-byte PCB file was not treated as a routed board.
- Firmware pin assignments are documented separately from verified physical wiring. See Pin assignments.

## What is not established

No independent gesture-classification accuracy, between-session generalization, measured sEMG-to-motion latency, force, torque, angular range, repeatability, stall current, electrical isolation, physical emergency stop, or human-use safety is established. No human experiment or live serial acquisition was performed in this migration.

The repository is not a clinical device or a validated prosthesis. Electrode connection and powered actuation require a qualified electrical/mechanical safety review and independent bench verification.

## Data and rights boundary

Raw and partial EMG recordings, participant-level metadata, photos, the original ZIP, the internal manuscript, and third-party PDFs are excluded. The reviewed records did not establish participant consent/ethics status or redistribution permission. Project code and KiCad sources are included at the owner's request without a general reuse license. Only the InMoov meshes have a scoped upstream license notice; do not apply it to other repository files.

