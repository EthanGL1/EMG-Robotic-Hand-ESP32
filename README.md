# Two-channel sEMG robotic hand: project documentation

This public repository contains a concise project overview and an evidence-bounded status record for a five-servo robotic hand configured for two-channel surface electromyography (sEMG) input.

## Project status

The manuscript and evidence audit describe V4 threshold-based, collective open/close commands. A separate V5 sensitivity candidate was later compile-checked; it lowers thresholds and commanded angles but has not been uploaded or physically evaluated, and its source is not included here. An assembled hand-shaped prototype is documented in the private project archive, but this repository does not contain photographs, source code, schematics, CAD, or recordings. The available records do not establish independent gesture-recognition performance, measured hand latency, angular accuracy, repeatability, or safety. No validated physical-control claim is made.

Read [Project status](docs/PROJECT_STATUS.md), [Reproducibility and data boundary](docs/REPRODUCIBILITY.md), and [References](docs/REFERENCES.md).

## Scope and safety

This is a documentation-only status repository. It is not a construction guide, clinical device, or validated controller. The project has not passed physical electrical, mechanical, or human-use validation. Historical human recordings are not included; their ethics, consent, ownership, and redistribution status require documentation before any release.

## Rights

No license is provided because ownership and redistribution rights for the project's source code and design files have not been verified. Public visibility does not grant permission to reuse repository contents. Do not assume any license beyond applicable law.

## Version

Status assessed on 8 December 2026. The Mode 1 Python recorder is version 3.2.0 and uses runtime serial-port selection rather than a machine-specific port default. Its software suite passed 60/60 synthetic/offline tests in the recorded Windows/Python 3.15.2 environment. The port listing at closeout found no device, and no port or physical acquisition was tested. The underlying project remains under development; this repository records the evidence boundary at that date.
