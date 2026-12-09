# Development environment

## Python

Mode 1 uses CPython 3.15.2 on Windows with direct dependencies listed in `software/mode1/requirements-mode1.txt`. The recorded package versions are NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, and pyserial 3.5. This file is a direct dependency list, not a transitive lock.

The Windows legacy acquisition and analysis scripts target CPython 3.12 x64. Install their pinned packages from `software/requirements.txt` in a separate environment because the dependency sets and supported Python versions differ.

## Arduino

The versioned firmware compile target uses Arduino CLI 1.6.0, Espressif ESP32 platform 4.0.0, board FQBN `esp32:esp32:esp32`, and ESP32Servo 6.0.0. Run `firmware/compile_all.ps1` to compile the seven versioned sketches. The five legacy sketches are not included in that compile command.

Compilation checks source/build compatibility only. It does not upload firmware or verify the physical board, sensor wiring, sampling rate, servo power, or motion.

## KiCad and mechanics

Editable schematic/project sources are in `hardware/kicad/`. Use a KiCad version that can open the source files and record it with any generated reports. The STL files are in `cad/stl/`; the print guide describes a general FDM workflow. Printer-specific settings must be selected in the slicer for the actual machine, nozzle and filament.
