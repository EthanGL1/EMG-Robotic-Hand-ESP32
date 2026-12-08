# Electronics and materials bill of materials

The BOM separates items reported in project records from configured software targets, bench requirements, and upstream comparison parts. A quantity, model, vendor, or cost marked unknown was not inferred from a schematic, firmware pin, or online product listing.

## Project items and cost status

The canonical table is hardware/bom/BOM.csv. docs/BOM.csv is maintained as an identical compatibility copy. The two files must have matching SHA-256 hashes at release time.

The records contain only two cost notes: USD 2.00 reported for one nylon roll without a receipt, and USD 0.25 for the servo adapter with an unclear cost basis. No other purchase prices, receipts, labour, consumed amounts, or print costs are available. The project total and an auditable subtotal therefore cannot be calculated.

The five SG90N units and two AD8232 modules are reported/configured values, not independently identified hardware. A recent Mode 1 V3 wiring note names an ESP32S Dev Module, two three-lead AD8232 cable sets, and six electrode positions; it assigns the two OUT signals to GPIO34/35 and module power to 3.3 V/GND. This is a configuration record, not a physical continuity check. The board SKU, breakout wiring, electrode model, battery capacity, other wiring quantities, fastener size, and supplier are not fully documented. The note says LO+/LO− are unused and SDN may be left open only if a pull-up is confirmed on the exact breakout; otherwise follow that module's documented enable level. Verify the actual module before reproducing. Do not treat a reported 5 V battery as proof of a correctly rated servo supply. Determine the supply capacity from the exact actuators’ current requirements and validate wiring on a protected bench. Keep servo power off ESP32 logic rails.

PLA mass is a geometric estimate of 632.246 g for the 23-file set under the local inventory assumptions. Rounded per-file rows sum to 632.244 g, a 0.002 g difference caused by rounding; the grouped total is used for the reserve estimate. A 10–15% reserve suggests approximately 695–727 g; an ordinary 1 kg spool is a practical purchase size. This is not measured consumption, a slicer estimate, or the mass of a verified print.

## Separate upstream Hand i2 reference

The standard Hand i2 list is a comparator, not the BOM for the local five-SG90N configuration. The upstream page lists 25 M3×16 countersunk screws, 5 M3×4 countersunk screws, 1 M3×12 countersunk screw, 5 M1.5×4 flat-head screws, 5 springs of 3/16×1-3/4 in (about 4.8×44.5 mm), 6 JX-6225MG 300° servos, 3 m of 16-wire ribbon cable, 3 m of 0.8 mm braided fishing line rated 200 lb, 5 AH3503 sensors, 5 disk magnets of 2.5×1 mm, and 3 m of PTFE tube with 1.5 mm ID and 2.5 mm OD. See https://inmoov.fr/hand-i2/.

The separate 2020 small-servo design page names SG90 or JX-PDI1109MG as alternatives for the palm adapter and describes an elastic-thread configuration without the springs used in the standard i2 list. The local five SG90N report is not enough to establish that every upstream part or quantity applies. See https://inmoov.fr/inmoov-hand/.

## Assembly, electrical, and safety limits

This BOM is not a wiring diagram. The available schematics include variants and have recorded ERC findings. Physical continuity, isolation, electrode current, servo stall current, emergency-stop function, and powered movement were not verified. Resolve these questions through a qualified design review before human connection or powered actuation.
