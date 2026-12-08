# Project status

**Assessment date:** 8 December 2026  
**Repository scope:** Documentation only  
**Evidence status:** Internal documentary audit; physical operation not verified

## What is documented

The Mode 1 Python acquisition application is now labeled **OWO 3.2.0** and selects a serial adapter at runtime instead of assuming a machine-specific port. Its current software suite passes **60/60 offline synthetic tests** in the recorded Python 3.15.2 Windows environment. The closeout port enumeration found no available serial device; no serial port was opened. The user reports that the application works when connected, but this audit did not independently verify a connected acquisition. The D3/V3 firmware protocol, OWO filter settings, output fields, and scientific results were not changed by this portability closeout.

The project records describe an ESP32-based hand with two sEMG input channels and five servos. The V4 source configures adaptive envelope thresholds and collective open/close commands. It does not implement independent finger movement, a pinch gesture, or a trained classifier. A separate hand-shaped assembly is documented in the private project archive.

After the V4 audit, a separate V5 sensitivity candidate was copied and compiled. It changes `FRAC_CIERRE` from 0.40 to 0.35, `FRAC_APERTURA` from 0.70 to 0.60, `K_REPOSO` from 4.0 to 3.5, and commanded open/close angles from 30°/150° to 25°/140°. This candidate has not been uploaded or tested physically; all reported results in the internal manuscript refer to V4. The candidate is not included in this documentation-only repository.

## What the available evidence does not establish

The audit did not establish physical sensor wiring, working electrode acquisition, independent recognition performance, generalization, measured end-to-end movement latency, angular accuracy, repeatability, or safe operation. A successful source compilation and static checks do not demonstrate that firmware was uploaded or that the hand moved as intended. The schematic review reports unresolved electrical-rule-check issues and does not represent a routed PCB.

No new human recording, electrode application, firmware upload, or physical actuation test was performed as part of the audit. The V5 compile result establishes source buildability only. Historical recordings are not redistributed here, and the records reviewed did not establish the required ethics, consent, ownership, or publication permissions.

## Work required before further claims

The electrical design, module modes and reference topology, wiring continuity, isolation, current limits, independent servo supply, physical stop, and pinch or stall hazards require engineering review and bench verification. Human testing requires the relevant ethics and consent determination. A future three-gesture protocol also requires a controller that implements and passes bench audit for the third gesture before data collection.

This status describes documentation evidence only. It is not a safety assessment, medical-device assessment, or authorization for human use.
