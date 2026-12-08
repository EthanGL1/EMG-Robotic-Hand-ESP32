# Known issues and open engineering work

- Physical Mode 1 acquisition was not available during release validation; host-side port listing found no device.
- Linux and macOS behavior has not been tested. No universal hardware driver guarantee is made.
- The KiCad schematic export has 31 ERC errors and 7 warnings. A 79-byte PCB placeholder was excluded.
- No dedicated servo supply capacity, stall current, rail sag, common-ground wiring, isolation barrier, input-current limit, or E-stop has been physically verified.
- Robot joint-level DoF/RoM, print settings, tendon friction, load capacity, torque and repeatability remain unmeasured. The provided meshes are not a complete parametric CAD package.
- Participant consent, ethics approval and redistribution permissions for raw/partial records were not established; such records are excluded.
- No blanket license is included for the project code, schematics or documentation. Only the attributed upstream InMoov STL meshes have a scoped CC BY-NC 3.0 notice.
- Direct Python dependencies are listed but no full transitive lockfile is included.
