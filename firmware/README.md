# Firmware

## Versioned firmware

Seven sketches form the compile set: one Mode 1 D3/V3 acquisition sketch and six Mode 3 control sources. The two V1 sources are retained as separate historical files. Mode 3 V4 is the reference controller; V5 is a separate sensitivity/angle candidate.

Run the compile set from the repository root with:

```powershell
powershell -ExecutionPolicy Bypass -File firmware\compile_all.ps1
```

The script compiles the versioned sketches only. It does not upload to a board or verify wiring and physical motion.

## Legacy Windows sketches

Five additional source sketches are preserved in `legacy_candidates/mode1/` and `legacy_candidates/mode3/`. They use alternate serial framing, lead-off and servo pin maps. Their exact pin settings are listed in `../docs/PINOUT.md`. Select the matching Python script in `../software/legacy_windows/` when using one of these legacy protocols.

Do not mix firmware modes or infer wiring from a filename. Verify the actual ESP32 board and sensor breakout before connection. See `CATALOGO_VERSIONES.md` for the versioned sketches and source hashes.
