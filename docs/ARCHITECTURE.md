# Architecture

**Snapshot:** 8 December 2026. The diagram describes configured software and signal paths; it does not certify the physical wiring.

```mermaid
flowchart LR
  A[AD8232 channel 1] -->|GPIO34 ADC| B[ESP32 Mode 1 D3/V3]
  C[AD8232 channel 2] -->|GPIO35 ADC| B
  B -->|USB serial D3 frames| D[OWO 3.2.0 recorder]
  D --> E[CSV and JSON session files]
  D --> F[Offline plots and quality flags]
  G[ESP32 Mode 3 V1 to V5] -->|configured five servo outputs| H[Collective open and close command]
```

Mode 1 and Mode 3 are separate firmware paths. Mode 1 acquires two ADC channels and records serial frames; it has no servo control. Mode 3 reads two analog channels and commands five outputs collectively; it is not a gesture classifier. The hand controller does not consume the Mode 1 CSV or its Python analysis at runtime.

| Component | Input | Output | Evidence/limit |
|---|---|---|---|
| Mode 1 D3/V3 firmware | ADC1 GPIO34 and GPIO35 | Sequenced and timestamped D3 serial frames with raw ADC, conversion fields and CRC | Compiled; no physical rate or analog calibration measured |
| OWO Python 3.2.0 | D3 frames and pseudonymous session configuration | CSV/JSON and display | 61/61 synthetic/offline tests; no connected acquisition independently repeated |
| Mode 3 firmware | Two configured analog inputs | Five servo signal outputs | All seven sketches compiled; no upload or physical motion test |
| KiCad records | Schematic source variants | Logical connection documentation and rendered image | 31 ERC errors and 7 warnings recorded; not a safety approval |
| STL assets | Upstream InMoov meshes | Seven right-hand part meshes | No parametric source or verified local print/assembly settings |
