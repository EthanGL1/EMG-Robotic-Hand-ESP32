# Scientific and engineering scope

The repository describes an experimental EMG robotic-hand implementation. The available evidence supports software configuration, offline processing examples and firmware build information. It does not establish clinical validity or participant-independent gesture recognition.

Mode 3 V4 applies fixed thresholds to two EMG channels and commands five servos collectively. V5 is a separate parameter candidate. The approximately 129 ms threshold-to-final-servo-command interval derived from V4 source timing is not a measured signal-to-motion latency.

The CSV recordings in `data/raw_csv/` are repeated samples from recorded sessions. They do not provide an independent test cohort. No model weights or held-out participant evaluation are packaged here.

The system has not been validated for medical use, prosthetic use, electrical isolation, electrode safety, physical latency, force, torque, or repeated mechanical loading.
