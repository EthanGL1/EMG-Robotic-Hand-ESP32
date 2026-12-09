# Mode 1 — OWO 3.2.0 and D3/V3 acquisition

This mode acquires two AD8232 output channels through an ESP32 and records D3 frames. It does not classify gestures or control servos. OWO 3.2.0 is the Python application label; D3/V3 is the separate firmware version.

## Portable serial setup

The serial port is not fixed to COM4 or another machine-specific name. With no explicit port, the application selects one recognized adapter, asks the user to choose if multiple are present, and exits with a clear status if none is present. Listing ports, help, and version do not open a serial session. Use one serial client at a time.

## Signals and protocol

- Flexor output: GPIO34; extensor output: GPIO35.
- ADC configuration: 12-bit; sampling target: paired 1 kHz frames; serial target: 921600 baud. These are configured targets, not measured acquisition performance.
- D3 fields include sequence, device timestamp, raw ADC, voltage conversion, channel skew, missed-sample count, and CRC-16.
- The application labels the protocol task with rest and seven active labels, eight repetitions by default, and a planned duration of 404 seconds. These are protocol settings, not a completed participant session.
- OWO filtering is causal: second-order Butterworth bandpass 20–450 Hz, 60 Hz notch, and trailing RMS over 150 samples.
- CSV fields keep ADC raw and processed channels separate, including emg1_raw, emg2_raw, emg1_filtered_mV, and per-channel RMS fields. Processing is causal and does not use filtfilt.
- The model_prediction field remains empty; this recorder does not classify or drive the hand.

## Install and run

From the repository root, install the direct requirements in this folder and run the wrapper:

    python -m pip install -r "software_emg/mode1/requirements-mode1.txt"
    python "software_emg/mode1/doctor.py"
    python "software_emg/mode1/OWO.py" --version
    python "software_emg/mode1/OWO.py" --help
    python "software_emg/mode1/OWO.py" --list-ports

Choose a port reported by the local system; do not substitute a fixed COM number from another computer. The current release was tested only in the recorded Windows/Python 3.15.2 environment. Other operating systems were not tested.

## Tests and limits

The test suite uses synthetic serial frames and offline fixtures. Run it with the command in docs/REPRODUCIBILITY.md. The 61/61 recorder tests passed again during this reconciliation, but those tests do not validate electrodes, sensor wiring, actual sample rate, analog calibration, electrical isolation, physical actuation, or latency. User-reported successful connected operation was not independently repeated. See docs/PINOUT.md for the configured pin list; physical wiring is not verified.

The local Windows bundle also contains a separate legacy `OWO.py` line-protocol recorder. It is not OWO 3.2.0 and does not parse D3/V3 CRC-framed data. This release recorder also accepts an explicitly marked legacy three-column stream. Keep the package entry point and its versioned tests unless a candidate is ported and passes the protocol, regression, and review gates in docs/LOCAL_SOURCE_RECONCILIATION.md.

