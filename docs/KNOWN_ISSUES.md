# Known engineering limitations

| Area | Current limit | Next engineering check |
|---|---|---|
| Mode 1 sampling | Firmware targets paired 1 kHz frames; actual rate, channel skew and sample loss have not been measured on hardware | Capture a hardware timer/logic-analyzer trace and compare sequence counters |
| EMG scaling | ADC conversion and breakout gain vary with board and module | Verify the exact ADC range and calibrate against an appropriate signal source |
| Mode 3 control | Thresholds are fixed during runtime; all five servo commands act collectively | Tune with safe mechanical stops and measure response with synchronized timestamps |
| Servo power | Actuator current, source capacity and ground routing depend on the selected servos | Measure stall and transient current; verify supply and wiring before motion |
| KiCad | The baseline schematic has a prior ERC record of 31 errors and 7 warnings; no current ERC report is included | Run ERC in the installed KiCad version and review each finding against the exact source |
| Mechanical fit | The 23 STL files are an incomplete set; no complete assembly or fit check is supplied | Confirm scale, tendon path, pulley clearance and joints in an unpowered bench setup |
| Printing | Printer, slicer, nozzle and filament are not specified | Select and validate machine-specific settings in the slicer |
| Data evaluation | CSVs contain session repetitions, not a held-out participant cohort | Define independent sessions/participants and a leakage-resistant evaluation split |

Pin assignments describe code configuration. They are not a checked wiring harness or safety certification.
