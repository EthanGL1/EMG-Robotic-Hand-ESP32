# Engineering pillars and evidence boundary

**Assessment date:** 8 December 2026. **Purpose:** transfer the engineering state without filling missing measurements with assumptions. All values marked “configured” come from source or schematic records; they are not physical measurements.

## 1. Mechanical origin and modifications

The release contains a selected set of 23 local STL files, 48 geometric mesh bodies, in four top-level folders and five inventory categories. The set combines InMoov-derived parts with documented preparation changes: five SG90 pulley cavities were circularized to nominal 5.10 mm, the 29 mm main gear was extracted and translated to the print origin, six additional bodies from the source gear file were separated, and a previously prepared reinforced RotaWrist3 variant was retained. An exact upstream byte comparison was not performed. No project-authored parametric CAD, STEP, F3D, or FreeCAD source was found. This is an incomplete right-hand selection; fit, tendon routing, tolerances, strength, and complete assembly are unverified.

## 2. Print settings

| Part group | Upstream guidance | Local print record |
|---|---|---|
| Covers, palm cover, finger tips | InMoov Hand i2 page: up to 0.25 mm resolution, 30% infill, 2 mm wall; support required; raft if needed by the printer | PLA/20% gyroid is a local material estimate; no actual spool, printer, slicer, or completed print record is identified |
| Hand, fingers, pulley, adapter, transmission, forearm, wrist | Use part-specific upstream orientation/support guidance when available; do not transfer upstream settings as local observations | A starting reference is recorded in `cad/stl/PRINTING_GUIDE.md`: 0.20 mm hand/adapter/covers/forearm, 0.16 mm pulleys/transmission/wrist, 4–5 walls, and ≥0.8 mm top/bottom. Machine-specific temperatures, support, orientation, and fit remain unverified |

The upstream values are references only. The local values describe an estimate and preparation starting point, not settings proven on a particular printer or completed print. STL units are not encoded by the file format; verify the slicer's reported dimensions before printing.

## 3. Biomechanics, degrees of freedom, range, and torque

The controller provides collective open/close commands and five servo output channels. This does not establish five independently controlled mechanical degrees of freedom. The joint-level mechanical DoF and robot range of motion (RoM) were not measured. PWM degrees in firmware are commanded servo angles, not measured finger-joint angles.

Human reference values below are the mean ± SD reported in Table 2 of Ngeo et al. (2014) for 10 healthy participants. They are not universal limits and are not robot targets.

| Human joint | Study reference extension / flexion (degrees) | Local robot joint DoF/RoM |
|---|---:|---|
| Thumb CMC | 9.86 ± 21.17 / 50.06 ± 11.39 | Not measured |
| Thumb MCP | -3.05 ± 4.94 / 56.51 ± 8.34 | Not measured |
| Thumb IP | -4.52 ± 8.40 / 57.27 ± 18.01 | Not measured |
| Index MCP | -39.97 ± 15.00 / 62.29 ± 14.27 | Not measured |
| Index PIP | -14.95 ± 12.42 / 72.55 ± 16.87 | Not measured |
| Index DIP | -16.96 ± 13.97 / 45.51 ± 22.25 | Not measured |
| Middle MCP | -34.07 ± 10.29 / 69.39 ± 11.61 | Not measured |
| Middle PIP | -16.87 ± 12.88 / 80.07 ± 16.52 | Not measured |
| Middle DIP | -15.15 ± 11.77 / 57.07 ± 22.42 | Not measured |
| Ring MCP | -26.35 ± 10.71 / 62.51 ± 11.04 | Not measured |
| Ring PIP | -15.34 ± 11.44 / 88.58 ± 14.21 | Not measured |
| Ring DIP | -14.52 ± 11.36 / 58.94 ± 19.99 | Not measured |
| Little MCP | -14.31 ± 12.59 / 69.27 ± 6.07 | Not measured |
| Little PIP | -14.66 ± 12.59 / 72.94 ± 14.27 | Not measured |
| Little DIP | -10.09 ± 8.45 / 84.54 ± 12.60 | Not measured |

A numeric torque estimate is not supportable without an identified actuator torque curve, pulley radius, tendon path and friction, linkage geometry, supply voltage under load, and target external load. A future estimate should start with the measured tendon force and effective radius, for example tau_servo >= sum(F_tendon_i * r_i) / eta, then separately account for gravity, joint friction, elastic return, and safety factor. None of those local input quantities is measured here; no numeric force/torque claim is made.

## 4. Power discipline

Design requirement: servos must never be powered from the ESP32 USB, 5 V, or 3.3 V logic rail. Use a separate supply rated from measured stall/startup current and provide a documented common-ground topology only where the circuit design calls for it. The schematic labels a 5 V source and common ground, and a firmware comment recommends a dedicated 5–6 V supply; neither proves the actual wiring or adequacy. No servo stall-current measurement, rail sag, capacitor selection test, or total-current measurement is available.

## 5. Firmware behavior and safety controls

The versioned source is in firmware/. Mode 3 V4 sends a commanded open position on startup and then performs synchronous calibration. This is not a mechanical homing procedure. The control loop avoids a literal long delay() call but uses a busy-wait sampling tick; calibration and re-calibration block normal control while sampling. The BOOT input toggles Servo.detach(), which removes PWM control signals but does not isolate servo power. There is no verified hardware E-stop or fail-safe state. V4 is collective threshold control, not a trained classifier.

## 6. Quantitative validation

The OWO 3.2.0 application has a recorded 61/61 synthetic/offline software-test result. This tests code paths, not serial hardware or sEMG acquisition. The V4 129 ms figure is a source-derived interval from filtered-envelope threshold crossing to the fifth Servo.write; less than 149 ms adds one nominal 50 Hz PWM frame. Neither endpoint measures physical movement, and the one-second post-fist refractory period can delay opening. No independent accuracy/F1, physical latency, force, torque, SNR, angular error, repeatability, or measured sampling-rate result is available.

Historical data audits are descriptive only: five CSVs contained 1,081,463 rows; four partial captures contained 6,861 rows and were incomplete. D05 is a single dual-channel session. The offline replay reused that session for calibration and evaluation, so its counts do not estimate independent accuracy.

## 7. Electrical safety and galvanic isolation

No evidence establishes that the electrode-connected subsystem is battery-only, galvanically isolated from the actuator supply or mains, or protected by verified input-current limits. The AD8232 is a front-end IC; a breakout and the complete system require separate review. The LO pins are configured in V4, but their physical connection and behavior were not checked. Do not connect electrodes to a person on the basis of this design record. No human-use or clinical safety claim is made.

For printing, the project records a generic PLA reference profile, but the actual printer, slicer, filament brand, machine parameters, and finished-print settings are unrecorded. Follow the safety data sheet for the actual filament, adhesives, solvents, and finishing compounds; control particulate exposure and use appropriate ventilation and PPE. No chemical post-processing is documented as performed.

## 8. Reproducible documentation and BOM

Source locations, version identifiers, pin assignments, tests, dependencies, and restore steps are linked from the repository README and docs/REPRODUCIBILITY.md. The local evidence supports reproducible offline software tests in one Windows/Python environment; it does not support cross-platform or physical reproduction.

BOM.csv records known and unknown quantities/costs. The total is intentionally not calculated because project prices and several specifications are absent or ambiguous. Upstream InMoov parts are not substituted for the local project's actual purchase list.

