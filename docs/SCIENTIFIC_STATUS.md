# Scientific status

This repository is an engineering snapshot, not a scientific validation package. It includes firmware, acquisition software and synthetic tests, a schematic, upstream mechanical meshes, and documentation. It excludes source participant records and the internal article.

The Mode 3 V4 implementation uses threshold-based collective open/close commands. The V5 sketch is a separate sensitivity candidate compiled from source; it has not been uploaded or physically evaluated. Existing manuscript results refer to V4. The 129 ms threshold-to-fifth-`Servo.write` interval is derived from configured/source timing and must not be described as measured physical latency.

The robotic hand's joint-level degrees of freedom, range of motion, tendon force, torque, servo stall current, sampling performance, electrical isolation, repeatability, and human-use safety have not been measured in the verified release evidence. Human anatomical ranges in `ENGINEERING_PILLARS.md` are literature comparators, not device results. Reuse requires independent review of the original references and hardware.
