# Firmware

The catalogue lists seven distinct release sketches: one Mode 1 D3/V3 acquisition firmware and six Mode 3 hand-control sources, including two V1 copies with different hashes. Each sketch has its own directory. Mode 3 V4 is the manuscript baseline; V5 is a separate compile-only candidate. Four unversioned sketches in the separately reviewed local source bundle were not added because they use different baud rates, pin assignments, and text protocols; see `../docs/LOCAL_SOURCE_RECONCILIATION.md`.

The control firmware depends on Arduino ESP32 platform 4.0.0 and ESP32Servo 6.0.0 in the recorded environment. No sketch was uploaded to a board in this migration. Check the exact board variant and pinout before compiling or wiring.

The BOOT input in V4 calls Servo.detach(); it does not disconnect actuator power. The five servos receive collective open/close commands. Do not describe this behavior as independent finger control or as a verified emergency stop.

