# Reproducibility and data boundary

The latest software closeout identifies the acquisition application as OWO 3.2.0. The tested local environment was Python 3.15.2 on Windows with NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, and pyserial 3.5. Its 60/60 test result is synthetic/offline; the closeout port listing found no device, and no physical acquisition was performed. These version details describe the tested environment and do not establish compatibility across every operating system or adapter.

This repository is not an executable reproduction package. It contains no firmware, acquisition code, analysis code, source recordings, partial recordings, participant-level metadata, CAD, schematic, photographs, or manuscript files.

The underlying evidence was inspected in a private project workspace. The source snapshot, recording files, and generated analysis artifacts are not included, so readers cannot independently reproduce the local row counts, timing calculations, or figure generation from this repository. The separately compile-checked V5 candidate is also excluded; its build result demonstrates compilation only and cannot be reproduced from this documentation package. Those results are reported only as documentary audit findings, not as independent performance estimates.

The historical recording archive includes human-derived physiological data. The reviewed project records did not establish consent, ethics status, ownership, or redistribution permissions sufficient to release those data. Keep the archive and participant-level metadata private unless those requirements are resolved and a separate release is explicitly approved.

A future computational release should identify the exact source revision and toolchain; distinguish source-level timing from measured latency; define the participant or session split before evaluation; separate calibration from held-out evaluation; and release only files with confirmed ownership, license, and ethics permissions. This public repository does not yet support those steps.
