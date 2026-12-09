# Known issues and open engineering work

- Physical Mode 1 acquisition was not available during release validation; host-side port listing found no device.
- Linux and macOS behavior has not been tested. No universal hardware driver guarantee is made.
- A historical KiCad ERC audit of the baseline schematic recorded 31 errors and 7 warnings. This reconciliation did not rerun KiCad, so these are historical findings, not a fresh result or a claim about an exported image. See the schematic source and preserve the detailed audit record with any new run. A 79-byte PCB placeholder remains excluded.
- `kicad-cli` is not installed in the current environment, so the historical ERC result could not be independently refreshed in this reconciliation.
- No dedicated servo supply capacity, stall current, rail sag, common-ground wiring, isolation barrier, input-current limit, or E-stop has been physically verified.
- Robot joint-level DoF/RoM, print settings, tendon friction, load capacity, torque and repeatability remain unmeasured. The provided meshes are not a complete parametric CAD package.
- Participant consent, ethics approval and redistribution permissions for raw/partial records were not established; such records are excluded.
- No blanket license is included for the project code, schematics or documentation. Only the attributed upstream InMoov STL meshes have a scoped CC BY-NC 3.0 notice.
- Direct Python dependencies are listed but no full transitive lockfile is included.
- The unversioned Windows source bundle contains legacy serial framing, alternate servo pins, and unpinned dependencies. It was not substituted into the tested release; see docs/LOCAL_SOURCE_RECONCILIATION.md.
