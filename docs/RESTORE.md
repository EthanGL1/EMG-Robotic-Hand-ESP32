# Restore and run

## Clone

    git clone https://github.com/EthanGL1/EMG-Robotic-Hand-ESP32.git
    Set-Location EMG-Robotic-Hand-ESP32

## Python recorder

Use Python 3.15.2 to match the recorded closeout environment. Create a virtual environment, install direct requirements, then inspect the CLI and run synthetic tests:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r "software_emg/mode1/requirements-mode1.txt"
    python "software_emg/mode1/doctor.py"
    python "software_emg/mode1/OWO.py" --version
    python "software_emg/mode1/OWO.py" --help
    python -B -m unittest discover -s "software_emg/mode1/grabacion_emg_v3/tests" -p "test_grabador_emg_v3.py" -v

The test suite is offline and synthetic. To acquire data, use the matching D3/V3 firmware, check the actual serial adapter and wiring, and follow the Mode 1 guide. Do not run a second serial monitor at the same time. No connected acquisition was independently verified by this snapshot.

## Compile firmware (no upload)

Install Arduino CLI, ESP32 platform 4.0.0, and ESP32Servo 6.0.0 using their official instructions. Then, for example:

    arduino-cli compile --fqbn esp32:esp32:esp32 "firmware/mode1/emg_grabar_v3"
    arduino-cli compile --fqbn esp32:esp32:esp32 "firmware/mode3/v4_baseline/mano_abrir_cerrar_v4_latency"

Compilation does not prove wiring, firmware upload, safe states, or actuator motion. Review the version catalogue, pin assignments, and engineering evidence before connecting hardware.

## Rollback

The repository is a fresh snapshot export layered on the existing remote history; it does not contain the private workspace's .git history or data archive. To roll back a local clone, use a new clean clone of the preceding remote commit or inspect the commit diff. Do not copy private contexto, raw recordings, photos, or the original ZIP into a public clone.

