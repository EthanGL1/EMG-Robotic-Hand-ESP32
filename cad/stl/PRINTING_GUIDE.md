# General FDM print preparation guide

## Scope and supplied files

This guide describes a workflow that can be adapted to different FDM printers. It is not a universal slicer profile. The printer, slicer, nozzle, filament brand and spool, measured filament diameter, build volume, and bed surface for this release were not specified. No printer profile, material choice, verified scale, or G-code is supplied.

The selected mesh set contains 23 binary STL files and 48 geometric mesh bodies across four top-level folders and five inventory categories. It is incomplete and is not a mechanically validated hand kit. Review cad/stl/MANIFEST.csv and the Spanish inventory in cad/stl/STL_derecha/Documentacion/ before selecting parts. STL does not store a unit declaration; confirm dimensions in the slicer against a known reference before printing.

The inventory includes material and mass estimates based on assumptions. They are not slicer estimates, measured filament consumption, or evidence that a particular profile was used. A prior local preparation note is preserved at reference_originals/stl_preparation_2026-12-08/Guia_impresion_y_montaje_original_unverified.txt for traceability. Its numerical settings are unverified and are not adopted as a current profile.

## Select settings for the actual printer

Start with the machine manufacturer's slicer profile and the specifications for the exact filament spool. Confirm the following for the printer and material in use:

- Printer model, firmware, usable build volume, build surface, and installed nozzle diameter.
- Slicer name and version, selected machine profile, and material profile.
- Filament material, brand, spool or lot, and measured diameter.
- Temperature, speed, cooling, flow, and retraction settings supported by the printer and filament documentation.
- Layer height, line width, wall count, infill, supports, adhesion aids, and part orientation for each selected piece.

There is no single numerical profile that works for every printer and filament. Follow the manufacturer's and slicer's recommendations, calibrate the machine as instructed, and record the values actually used. Do not export G-code until the exact printer and material profiles have been selected.

## Workflow

1. Match each STL to the inventory and confirm that the selected version belongs to the intended assembly. A file may contain multiple mesh bodies; do not assume one mesh body is one separate part or multiply a part without checking the assembly instructions.
2. Inspect the mesh in the slicer. Confirm its displayed dimensions and scale against a known reference; do not apply an automatic scale correction based only on a units label.
3. Select an orientation based on the part geometry and the slicer's layer preview. Add supports only where the selected orientation and preview require them. Check holes, tendon paths, joints, pulley features, thin walls, and support removal access.
4. Use the printer manufacturer's calibration procedure and print a small calibration object first. Then print one low-cost representative part and measure its dimensions and fit before preparing the rest of the set.
5. Review every layer, support interface, wall, thin feature, and build-volume boundary in the slicer preview. Calculate filament use from the actual sliced plates and settings; include supports, adhesion material, purge, and expected calibration or failed prints.
6. Save the slicer project and selected machine/material profiles separately from the STL files. Record the G-code hash for each print job when reproducibility is required.
7. Check tendon routing, pulley retention, clearances, and assembly without power. The STL set alone does not verify servo fit, torque transfer, strength, or mechanical safety.

## Assembly and limits

The 23-file set is incomplete. Verify that every required structural, joint, tendon, wrist, and retention part is present before printing a full assembly. Confirm clearances and retention in an unpowered bench setup. Stop if a part binds, cracks, or does not retain its fastener or tendon. Do not wear-test the mechanism or use it on a person.

No completed assembly, fit test, strength test, or print outcome is documented for this release. Printing instructions and inventory estimates do not establish mechanical safety.

## Reproducibility record

For each print, record the printer model and firmware, slicer and version, machine and material profile, nozzle, bed surface, filament material/brand/lot and measured diameter, temperatures, speeds, layer height, line width, wall count, infill, supports, adhesion settings, orientation, scale, estimated mass from the slicer, G-code SHA-256, and print outcome.

For source-design attribution and the applicable license scope, see cad/stl/README.md and docs/THIRD_PARTY_NOTICES.md. Consult the official InMoov guidance for the identified part version; do not treat upstream settings as verified settings for a different printer.
