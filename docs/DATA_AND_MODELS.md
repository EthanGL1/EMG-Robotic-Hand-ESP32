# Data and model availability

## Raw measurements

Five project CSV recordings are stored under `data/raw_csv/`. Four contain one analog signal channel; one contains flexor and extensor channels. All include timestamps and task labels. Column definitions and row counts are listed in `data/raw_csv/README.md`.

The files contain recorded signal samples. They do not by themselves establish electrode placement, sensor calibration, participant-independent performance, a valid clinical measurement, or a model's generalization.

## Processed results and models

`data/processed_results/` is the destination for derived tables and figures. A result should identify its source files, software version, processing parameters, units, and evaluation split. No processed metrics or trained model weights are included in the current data package.

The OWO Mode 1 application records and displays EMG data; it does not infer gestures or control the servos. The Mode 3 firmware uses fixed signal thresholds and sends collective open/close commands.
