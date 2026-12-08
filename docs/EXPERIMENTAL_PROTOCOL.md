# Experimental protocol status

No new human or hardware experiment was run for this migration. The source software documents a Mode 1 protocol configuration with an initial rest phase, seven active labels, eight repetitions by default, and 404 seconds planned duration. Those are application settings, not a completed session or validated clinical protocol.

The previous Mode 3 V4 timing analysis is a source-level calculation. It starts at a filtered-envelope threshold event and ends at the fifth `Servo.write`; it is not a physical sEMG-to-motion measurement. No independent accuracy, F1 score, signal-to-noise ratio, physical sampling rate, angular range, force, or torque result is available in this release.

Human acquisition requires separate ethics, consent, electrical safety, privacy, and data-management review. Do not treat an empty or synthetic fixture as participant evidence. See `DATA_AND_MODELS.md`, `ENGINEERING_PILLARS.md`, and `REPRODUCIBILITY.md` for the evidence boundary.
