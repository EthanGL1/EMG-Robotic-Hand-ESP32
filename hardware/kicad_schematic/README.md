# KiCad schematic source

Two distinct schematic variants are preserved; neither is represented as electrically validated.

| Variant | Local source file | SHA-256 | Disposition |
|---|---|---|---|
| Main hand-control schematic | baseline/hand_control.kicad_sch | 7C9B3740C02A50D9370E7E7D3318095371910BC564DA085CFDAC3C2FC6647B95 | Exported to hardware/diagrams/schematic_overview.svg and .png |
| Alternate without LO labels | alternate_no_lo/hand_control_no_lo.kicad_sch | C2B6E3F29E7B67F166E9390DCA217D015E2BEC7764F629648761B27F7D946924 | Historical variant; not selected as the active controller design |
| KiCad project settings | baseline/hand_control.kicad_pro | 969B3A1CA2541D079CA1C9ADCD73D752287C581EB466B2A1E41CA7B85F26C5A4 | Paired with the main variant |

The source audit recorded 31 ERC errors and 7 warnings. The included PCB file in the local workspace was 79 bytes and is not a routed board; it is not included. Local editor state, lock files, and the nested .history Git repository are also excluded.

The V4 firmware configures GPIO34/35 for EMG, GPIO32/33/25/27 for LO signals, GPIO23/22/21/19/18 for servo signals, and GPIO0 for the BOOT input. These are software assignments; physical wiring continuity was not checked. The image is not a wiring/safety approval. Review docs/PINOUT.md and docs/ENGINEERING_PILLARS.md.

