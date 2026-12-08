# Environment and dependencies

The current verification was performed on Windows 11 x64 using Python 3.15.2, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, and pyserial 3.5. `python -m pip check` reported no broken requirements. The direct Python requirements are listed in `software_emg/mode1/requirements-mode1.txt`; a full transitive lockfile is not included.

Firmware compilation used Arduino CLI 1.6.0, ESP32 platform package `esp32:esp32` 4.0.0, and the `esp32:esp32:esp32` board target. This records the local compile environment, not a universal toolchain lock. The package includes a PowerShell compile script for Windows. No Linux or macOS run was performed.

KiCad CLI 10.0.7 was used to export the baseline schematic vector image; a 300 dpi raster image was derived for display. The project source audit recorded 31 ERC errors and 7 warnings. The exported drawing is not an electrically verified PCB or wiring guide.

Python commands, from the repository root:

```powershell
python -m pip install -r "software_emg/mode1/requirements-mode1.txt"
python "software_emg/mode1/OWO.py" --version
python "software_emg/mode1/OWO.py" --help
python "software_emg/mode1/OWO.py" --list-ports
```

Choose an interpreter and environment appropriate to the host system. The serial-port API is selected at runtime; supported adapters and behavior on other operating systems have not been independently tested here.
