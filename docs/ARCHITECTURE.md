# System architecture

The repository contains two separate operating modes. Mode 1 acquires and stores two EMG channels. Mode 3 reads EMG thresholds and commands five servos collectively. Mode 1 data are not streamed to the Mode 3 hand controller at runtime.

| Component | Input | Output | Repository path |
|---|---|---|---|
| Mode 1 D3/V3 firmware | AD8232 OUT on GPIO34 and GPIO35 | Sequenced D3/V3 serial frames with timestamps, ADC fields and CRC | `firmware/mode1/` |
| Mode 1 OWO recorder | D3/V3 frames over USB/UART at 921600 baud | Display and session files | `software/mode1/` |
| Mode 3 hand firmware V1–V5 | EMG analog channels and version-specific lead-off inputs | Five collective servo signals | `firmware/mode3/` |
| Legacy Windows tools | Legacy text serial protocol or CSV input | Recording, plotting and offline analysis | `firmware/legacy_candidates/`, `software/legacy_windows/` |
| KiCad design sources | Editable schematic data | Schematic/project files | `hardware/kicad/` |
| Mechanical set | 23 selected STL meshes | Hand, transmission, forearm and wrist parts | `cad/stl/` |

The connection map is documented in [PINOUT.md](PINOUT.md). The system flow is illustrated in [diagrams/system-architecture.md](diagrams/system-architecture.md). The BOM is under `hardware/bom/`.

The controller versions are threshold-based experiments. They do not establish independent finger control, trained gesture classification, measured signal-to-motion latency, physical safety, or a validated hand assembly.
