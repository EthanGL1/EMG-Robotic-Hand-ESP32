# Proyecto EMG en Windows

Esta carpeta es tu MANO_GRABACION de la Mac, lista para Windows. Los scripts de Python ya encuentran el ESP32 en los puertos COM de Windows.

## 1. Copiar la carpeta
- Descomprime `MANO_GRABACION_windows.zip` en una ruta corta y sin tildes, por ejemplo `C:\EMG\MANO_GRABACION` (mejor fuera de OneDrive).

## 2. Driver USB del ESP32
- Conecta la placa con un cable USB de datos y abre *Administrador de dispositivos > Puertos (COM y LPT)*.
- Si ves "Silicon Labs CP210x USB to UART Bridge (COMx)" o "USB-SERIAL CH340 (COMx)", listo: anota el COM.
- Si no aparece o tiene un triangulo amarillo, instala el driver de tu chip: "CP210x Universal Windows Driver" (Silicon Labs) o "CH341SER.EXE" (WCH).

## 3. Arduino IDE 2
- Instalalo desde arduino.cc.
- *Archivo > Preferencias > URLs adicionales del gestor de placas*: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
- *Herramientas > Placa > Gestor de placas*: instala **esp32 by Espressif Systems** (no "Arduino ESP32 Boards").
- *Herramientas > Gestionar bibliotecas*: instala **ESP32Servo**.
- Placa: **ESP32 Dev Module**. Puerto: el COM del paso 2.
- Abre cada sketch desde su carpeta (`emg_grabar\emg_grabar.ino`, etc.). Si al cargar sale "Wrong boot mode", manten pulsado BOOT mientras dice "Connecting...".

## 4. Python
- Instala Python 3.12 (64 bits) desde python.org y marca **"Add python.exe to PATH"**.
- Doble clic en `instalar_librerias.bat` (instala pyserial, numpy, scipy, pandas, matplotlib, scikit-learn y torch; torch tarda).
- En Windows el comando es `py` (en la Mac era `python3`): por ejemplo `py OWO.py`.

## 5. VS Code
- Instala la extension *Python* de Microsoft y abre esta carpeta.
- *Ctrl+Shift+P > Python: Select Interpreter > Python 3.12*.
- Ejecuta con el boton de play como en la Mac.

## 6. Grabar
- Carga `emg_grabar\emg_grabar.ino` (flexores en GPIO34, extensores en GPIO35) y **cierra el Monitor y el Serial Plotter de Arduino**: en Windows un COM no se puede abrir desde dos programas.
- Ejecuta `OWO.py` (tu grabador de dos canales con grafica) o `grabar_abrir_cerrar.py` (protocolo de evaluacion).
- Si no encuentra el ESP32: `ver_puertos.bat` muestra los COM y puedes indicarlo a mano: `py OWO.py COM5`.
- Laptop **sin cargador** mientras tengas electrodos puestos.

## 7. Analizar
- `py modelo_emg_torch.py emg_dual_20261124_174114.csv` (sin argumento usa el `emg_*.csv` mas reciente de la carpeta).
