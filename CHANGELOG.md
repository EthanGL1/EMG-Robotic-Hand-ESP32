# Changelog

## 2026-12-08 — Repository reconciliation

- Compared the supplied Windows source bundle against the versioned release. Kept the tested Mode 1 D3/V3 recorder and the published Mode 3 versions because the unversioned candidates use different serial framing, baud rates, pin assignments, and unpinned dependencies.
- Recorded the source disposition and privacy boundary. The five local CSV recordings were inventoried by size and SHA-256 only; sample values were not decoded, and no files were copied.
- Fixed release-manifest generation to read tracked Git-index paths and use the same inventory for `PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt`; added regression tests.
- Extended ignore rules for Python environments/caches, Windows temporary files, build artifacts, and common raw EMG recording names.
- Corrected documentation to distinguish the historical KiCad ERC report from a current validation and to clarify the seven-sketch count by mode.
- Reran the 61 Mode 1 offline tests and added three passing manifest tests. All seven versioned sketches passed compile-only validation; no serial port was opened, firmware was uploaded, or hardware energized.

## 2026-12-08 — Mechanical and BOM closeout

- Replaced the previous seven-file STL subset with the current 23-file local selection, including path-level hashes, mesh counts, attribution, and known-change notes.
- Added an adaptable FDM printing guide and a detailed electronics/materials BOM that distinguishes reported values, requirements, unknowns, and cost gaps.
- Removed the public AGENTS.md and exported KiCad schematic/pinout diagrams while preserving editable schematic source files and text pin assignments.
- Updated the mechanical scope and license notices. No exact upstream mesh comparison, machine-specific G-code, physical fit check, or powered hand test was performed.

## 2026-12-08 — Engineering snapshot

- Added versioned Mode 1 D3/V3 and Mode 3 V1–V5 Arduino sketches and OWO 3.2.0 software with offline synthetic tests.
- Added seven attributed InMoov STL meshes, two KiCad schematic variants, a high-resolution render, and logical pinout diagram.
- Added evidence-bounded engineering, setup, reproduction, safety, data, rights, and restoration documentation.
- Excluded human recordings, partial captures, internal manuscript files, the original archive, PCB placeholder, KiCad editor history, and generated local artifacts.
- Recorded compile and software test results separately from unperformed physical validation.
