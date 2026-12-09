# Project status

**Snapshot:** 8 December 2026. This public snapshot contains versioned software sources, editable KiCad schematic sources, 23 selected InMoov-derived STL files, and engineering documentation. Software build records are separate from physical and scientific validation. The supplied local Windows source bundle was reviewed separately; its unversioned code and private CSV recordings did not replace or enter this public snapshot. See `LOCAL_SOURCE_RECONCILIATION.md`.

## Version map

| Mode | Version | Role | Evidence status |
|---|---|---|---|
| Mode 1 | D3/V3 firmware | Two-channel acquisition protocol; no servo control | Source and build records exist; the configured 1 kHz target and live acquisition were not measured in this release |
| Mode 1 | OWO Python 3.2.0 | GUI recorder for serial D3 frames | 61 offline synthetic recorder tests passed again in this reconciliation; no connected port or live sampling result is claimed |
| Mode 3 | V1, V2, V3 | Historical collective controllers | Preserved as distinct sources; physical operation is not established. The two V1 copies are labeled separately |
| Mode 3 | V4 | Baseline used in the internal manuscript | Static review and prior build records exist; no physical actuation is claimed |
| Mode 3 | V5 | Separate sensitivity/angle candidate | Compile-only record; it is not the manuscript baseline and has no physical or mechanical validation |

The controller sends five servo outputs as one collective open/close action. Five outputs do not demonstrate five independently controlled fingers. No trained gesture model is included; OWO's model_prediction field is not an inference result.

## Mechanical and electrical artifacts

- The selected mechanical package contains 23 binary STL files in four top-level folders, five inventory categories, and 48 geometric mesh bodies. The set is incomplete and not a validated hand kit.
- The preparation record notes a circularized SG90 pulley cavity, main-gear extraction and translation to the print origin, and a pre-existing reinforced RotaWrist3 variant. The source inventory and per-file hashes are included.
- No exact upstream-file comparison was performed. The local InMoov-derived assets are attributed under the upstream CC BY-NC 3.0 notice; see docs/THIRD_PARTY_NOTICES.md. This does not extend that license to unrelated project content.
- The STL format does not record units. No parametric CAD, STEP, 3MF, G-code, machine-specific slicer profile, verified fit, tendon routing, strength, or assembly validation is included.
- The local PLA estimate is 632.246 g for this selection under a recorded reference profile. It is not measured print consumption or a G-code estimate.
- Two KiCad schematic variants are included as editable sources. Exported schematic and pinout images are omitted from this release. A historical baseline audit recorded 31 ERC errors and 7 warnings; it was not rerun in this reconciliation and does not establish electrical safety.

## What is not established

No independent gesture-classification accuracy, between-session generalization, measured sEMG-to-motion latency, force, torque, angular range, repeatability, stall current, electrical isolation, physical emergency stop, or human-use safety result is established. No human experiment or live serial acquisition was performed in this migration.

The repository is not a clinical device or validated prosthesis. Electrode connection and powered actuation require an independent qualified safety review and bench verification.

## Data and rights boundary

Raw and partial EMG recordings, participant-level metadata, photographs, the original source ZIP, the internal manuscript, and third-party PDFs are excluded. The reviewed records did not establish participant consent, ethics status, or redistribution permission. Project code, KiCad sources, and documentation have no blanket reuse license in this repository. Only the attributed InMoov-derived meshes have a scoped upstream license notice.
