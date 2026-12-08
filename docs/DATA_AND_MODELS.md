# Data and model availability

## Data disposition

This repository contains no raw, partial, or participant-level sEMG recordings; recording metadata; participant identifiers; or consent documents. Historical and partial files remain in the private project workspace because the reviewed records do not establish the required ethics determination, consent, ownership, and redistribution permissions.

The local audit inventory reports five historical CSVs with 1,081,463 rows and four incomplete partial captures with 6,861 rows. Those are aggregate inventory counts only. The repository does not contain the files needed to independently reproduce those counts.

One historical file is a single two-channel session with eight repetitions per active label. Those repetitions are not independent participants. The exploratory replay used the same session for calibration and evaluation, so its 6/6 event counts and rest-interval counts are not held-out accuracy or generalizable false-actuation rates. No classification metric is reported as validated project performance.

## Models

No trained gesture classifier or model weights are included. OWO's model_prediction field is empty in this recorder workflow; the application acquires and labels data and does not infer gestures or control servos.

## Future release conditions

A future data release requires documented ethics/consent and redistribution permissions, a privacy assessment, a de-identification plan, a schema/data dictionary, file-level checksums, and an independent evaluation split. Do not add raw or partial recordings to this repository until those gates are resolved and the release is reviewed.

