# Local source bundle reconciliation

**Audit date:** 8 December 2026
**Repository baseline:** `77aea8fb8432b895d8aaeba9d59a5145c8784bc6` (`main`)
**Status:** source candidates inspected; active release files retained.

## Scope and handling

The Windows source folder supplied for this task contains 17 files: four Arduino sketches, five Python scripts, five CSV recordings, and three notes/dependency files. The five CSV files were inventoried by file metadata and SHA-256 digest; their values were not decoded, displayed, parsed as rows, plotted, or included in this repository because participant consent, ethics, ownership, and redistribution permissions were not established. The source folder and original files were left unchanged.

The local `LEEME_WINDOWS.md` asks for Python 3.12 and refers to `instalar_librerias.bat` and `ver_puertos.bat`; those two batch files are not present in the supplied 17-file folder. The versioned Mode 1 environment instead records Python 3.15.2 and pinned direct packages. This documentation mismatch was recorded rather than resolved by installing an unpinned candidate environment.

Python syntax was inspected with `ast.parse`; none of the source programs was executed. Several scripts initialize `serial.Serial()` at module or script startup and begin plotting or file operations, so they were not imported or run as part of this audit. No serial port was opened and no firmware was uploaded.

## Compatibility findings

| Source item | Observed configuration | Release compatibility |
|---|---|---|
| `emg_grabar/emg_grabar.ino` | 921600 baud, comma-separated timestamp and two channel values | Legacy three-column line protocol; the current OWO recorder can read it as legacy input, but it does not provide the D3/V3 sequence/ADC/CRC integrity fields. |
| `emg_ad8232/emg_ad8232.ino` | 115200 baud, text diagnostics and two signal channels | Diagnostic sketch; incompatible with the D3/V3 recorder protocol. |
| `mano_emg_1servo/mano_emg_1servo.ino` | 115200 baud, one servo on GPIO23, BOOT GPIO0 input | Separate single-servo experiment; not a replacement for the collective V1–V5 sketches. |
| `mano_emg_servos/mano_emg_servos.ino` | 115200 baud, five signals on GPIO22, 27, 26, 25, and 21 | Distinct pin/protocol variant from the published V4 baseline. Wiring has not been verified. |
| Local `OWO.py` | 921600 baud, legacy comma-separated line reader; constructs a serial object during startup | Not the published OWO 3.2.0 entry point and does not parse D3/V3 CRC-framed packets. The repository recorder supports D3/V3 plus an explicitly marked legacy three-column stream. Replacing the wrapper would remove D3 support and the tested entry point. |
| `grabar_emg_v2.py`, `grabar_abrir_cerrar.py` | Legacy serial recorders using the same line-oriented stream | No matching versioned release path; their run-time and CSV schemas have not been validated against the current firmware. |
| `modelo_emg_torch.py`, `revisar_calidad.py` | Separate analysis/diagnostic scripts | Optional legacy tools with side effects and dependencies absent from the current Mode 1 application. They are not part of the tested recorder runtime. |
| Local `requirements.txt` | Unpinned `pyserial`, `torch`, `numpy`, `pandas`, `scipy`, `scikit-learn`, and `matplotlib` | Not a reproducible lock and not a safe replacement for the pinned direct Mode 1 requirements. Do not install it as the release environment without a separate compatibility review. |

The local names and versions do not match the versioned public release layout. Mode 1 targets 921600 baud while Mode 3 V4 diagnostics use 115200 baud. The local OWO file hash does not match the public OWO entry point, and the remaining sketches/scripts have no exact filename counterpart in the current release. File dates and folder placement alone do not prove that a candidate supersedes a versioned source or was contributed by a particular collaborator.

## Disposition

- Keep the published Mode 1 D3/V3 firmware and OWO 3.2.0 recorder as the operational baseline.
- Keep the published Mode 3 history, the contributor's reachable Git history, and both KiCad schematic sources intact.
- Do not add the five local CSV recordings to Git or to any public manifest.
- Do not copy unversioned candidate code into operational paths until its protocol, pin map, dependency set, authorship, and regression behavior are reconciled against the current release.
- No tracked project file was deleted or overwritten because of this local source comparison.

## Promotion gate for a future version

Before promoting any local candidate, retain the original under a versioned path and record its source hash and provenance. Add a protocol/schema specification, compare firmware and Python framing/baud settings, parse only synthetic fixtures in tests, run the full offline suite and compile-only firmware validation, then review the diff with the collaborator. Connected acquisition, electrical continuity, electrode safety, servo motion, and measured latency require separate physical validation and are not inferred from source review.
