# Project package contents

The repository is organized into firmware, electronics, mechanical assets, software, raw data, processed-result storage and engineering documentation.

- `firmware/`: seven versioned sketches plus five preserved Windows variants.
- `hardware/kicad/`: editable schematic and project sources.
- `hardware/bom/`: electronics and materials inventory.
- `cad/stl/`: selected STL meshes, mesh inventory, attribution and general print guidance.
- `software/`: Mode 1 D3/V3 recorder, legacy Windows scripts, and separate dependency lists.
- `data/raw_csv/`: five original signal recordings.
- `data/processed_results/`: location and provenance requirements for derived results.
- `reference_originals/`: unchanged copies of the source Windows scripts, notes and sketches.
- `docs/`: system architecture, version mapping, setup, safety, data schema and reproducibility.

The package does not contain a manufacturing-ready PCB, parametric CAD source, STEP assembly, machine-specific slicer profile, G-code, validated human-use controller or trained gesture-classification model.
