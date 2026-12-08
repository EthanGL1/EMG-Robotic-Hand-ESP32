# Migration scope and exclusions

This public snapshot contains seven versioned Arduino sketches, the OWO Mode 1 Python application and its prior offline test report, 23 attributed InMoov-derived STL files, two editable KiCad schematic variants, and evidence-bounded engineering documentation.

The selected STL package replaces the previous seven-mesh subset. It contains 48 geometric mesh bodies in four top-level folders and five inventory categories: right-hand i2Hand, SG90 pulleys, i2 transmission, V4 forearm, and reinforced wrist. It is not a complete validated hand kit. CAD, printing, attribution, mesh hashes, and machine-adaptable guidance are documented under cad_stl/.

The public release does not include the original ZIP, raw or partial EMG recordings, participant-level metadata, photographs, internal manuscript files, third-party PDFs, the nested KiCad .history Git repository, local KiCad lock/editor state, or the 79-byte PCB placeholder. Exported KiCad diagram and pinout images are also omitted; editable schematic sources and text-only pin assignments remain.

There is no parametric CAD, STEP, 3MF, G-code, printer-specific slicer profile, verified physical pinout, measured force/torque, joint range of motion, stall-current result, physical latency, trained classifier, or independently validated human-use safety result. Public documents state these gaps instead of supplying estimates without input evidence.

Review docs/RELEASE_GUIDE.md and docs/CONTEXT_AND_CHECKPOINTS.md for the portable release process and checkpoint conventions.
