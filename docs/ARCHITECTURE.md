# Architecture

**Snapshot:** 8 December 2026. This text describes configured software and signal paths. It does not certify physical wiring or electrical safety.

## Data and control paths

1. The two configured AD8232 channels are read by the ESP32 Mode 1 D3/V3 firmware at GPIO34 and GPIO35.
2. Mode 1 sends serial D3 frames over USB to the OWO Python 3.2.0 recorder, which can save CSV and JSON session files and display offline quality information.
3. Mode 1 has no servo control. The hand controller does not consume the Mode 1 CSV or Python analysis at runtime.
4. The separate Mode 3 firmware reads two configured analog inputs and sends five servo outputs together for a collective open or close action. It is not an independent-finger controller or gesture classifier.

| Component | Input | Output | Evidence and limit |
|---|---|---|---|
| Mode 1 D3/V3 firmware | ADC1 GPIO34 and GPIO35 | Sequenced and timestamped D3 serial frames with raw ADC, conversion fields, and CRC | Build records exist; physical rate and analog calibration were not measured in this release |
| OWO Python 3.2.0 | D3 frames and pseudonymous session configuration | CSV/JSON and display | Prior synthetic/offline results are in the test report; no connected acquisition was independently verified |
| Mode 3 firmware | Two configured analog inputs | Five servo signal outputs | Six versioned Mode 3 sketches are preserved; the seventh sketch in the repository is the separate Mode 1 acquisition firmware. No physical motion test is claimed here. |
| KiCad records | Two editable schematic variants | Source design records | ERC findings remain; exported electrical diagrams are intentionally absent from this public snapshot |
| STL assets | 23 selected InMoov-derived binary STL files | 48 geometric mesh bodies in four top-level folders and five inventory categories | No complete validated kit, parametric source, or physical fit/assembly result |
| Electronics BOM | Project records and configured values | Reported, unknown, and required items separated | Exact variants, vendor, costs, power capacity, and wiring are not fully verified |

See docs/PINOUT.md for software-configured pins, hardware/bom/README.md for material inventory and scope, cad_stl/PRINTING_GUIDE.md for printer-adaptable steps, and docs/KNOWN_ISSUES.md for unresolved validation.

The unversioned Windows source bundle reviewed during the December 2026 reconciliation uses legacy serial framing and is not part of the active architecture. Its disposition is documented in docs/LOCAL_SOURCE_RECONCILIATION.md.
