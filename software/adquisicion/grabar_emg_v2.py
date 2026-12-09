# grabar_emg_v2.py - guarda la senal del ESP32 (1 o 2 sensores AD8232) en un CSV con la etiqueta de cada movimiento
# Uso: boton de ejecutar de VS Code, o en la terminal: py grabar_emg_v2.py (Windows) / python3 grabar_emg_v2.py (Mac)
#      Busca el ESP32 solo; para indicar el puerto: py grabar_emg_v2.py COM5  (o /dev/cu.xxx en Mac)
# Antes: carga emg_grabar.ino en el ESP32 y cierra el Serial Monitor/Plotter de Arduino.
# La herramienta compartida de calidad se ejecuta antes de grabar cuando esta disponible.
# Mientras graba abre una ventana con la actividad de cada sensor en vivo (el Serial Plotter de Arduino
# no puede abrirse a la vez porque el puerto lo usa este script).
import collections, csv, os, random, sys, threading, time
from pathlib import Path
import numpy as np
import serial                      # instalar: py -m pip install pyserial (Windows) o python3 -m pip install pyserial (Mac)
from serial.tools import list_ports

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SOFTWARE_DIR = REPOSITORY_ROOT / "software"
if str(SOFTWARE_DIR) not in sys.path:
    sys.path.insert(0, str(SOFTWARE_DIR))
from project_paths import RAW_DATA_DIR
SIGNAL_PROCESSING_DIR = SOFTWARE_DIR / "procesamiento_senales"

VER_GRAFICA = True                 # ventana con la actividad en vivo; pon False si la compu va lenta

# Chips USB-serie de las placas ESP32 (por su codigo de fabricante USB): Silicon Labs CP210x,
# WCH CH340/CH9102, FTDI y USB nativo de Espressif. Asi funciona igual en Windows (COM3, COM5...) y en Mac.
VID_ESP32 = (0x10C4, 0x1A86, 0x0403, 0x303A)
PISTAS = ("usbserial", "slab_usbtouart", "wchusbserial", "usbmodem", "cp210", "ch340", "ch910", "usb-serial", "usb serial")

def buscar_puerto():
    if len(sys.argv) > 1:                          # puerto indicado a mano: COM5 (Windows) o /dev/cu.xxx (Mac)
        return sys.argv[1]
    for p in list_ports.comports():
        texto = f"{p.device} {p.description} {p.hwid}".lower()
        if p.vid in VID_ESP32 or any(k in texto for k in PISTAS):
            return p.device
    print("No encuentro el ESP32. Revisa que el cable USB sea de datos y que el driver (CP210x o CH340) este instalado.")
    print("Puertos que veo:", ", ".join(p.device for p in list_ports.comports()) or "ninguno")
    print("Windows: Administrador de dispositivos > Puertos (COM y LPT). Mac: en la Terminal, ls /dev/cu.*")
    sys.exit(1)

PUERTO = buscar_puerto()
BAUD = 921600
CLASES = ["pulgar", "indice", "medio", "anular", "menique", "puno"]
REPETICIONES = 8                    # 6 clases x 8 = 48 movimientos (unos 5 min)
T_REPOSO, T_MOV = 3.0, 3.0          # segundos

orden = CLASES * REPETICIONES
random.shuffle(orden)               # orden al azar para no confundir el dedo con el cansancio
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
archivo = RAW_DATA_DIR / time.strftime("emg_%Y%m%d_%H%M%S.csv")

print("Usando el puerto:", PUERTO, flush=True)
ser = serial.Serial()
ser.port, ser.baudrate, ser.timeout = PUERTO, BAUD, 1
ser.dtr = False                     # evita que el ESP32 se reinicie o se quede bloqueado al abrir el puerto
ser.rts = False
ser.open()
time.sleep(1)

sys.path.insert(0, str(SIGNAL_PROCESSING_DIR))
try:
    from revisar_calidad import prueba
except ImportError as e:
    prueba = None
    print(f"Aviso: grabo SIN revision de calidad ({e}). Instala las dependencias de procesamiento_senales.")
if prueba is not None and not prueba(ser):
    if input("Hay algo en ROJO. Grabar de todos modos? (s/N): ").strip().lower() != "s":
        ser.close()
        sys.exit(0)

def contar_canales():               # 't_ms,mV' = 1 sensor; 't_ms,mV,mV_ext' = 2 sensores
    ser.reset_input_buffer()
    fin = time.time() + 3
    while time.time() < fin:
        p = ser.readline().decode(errors="ignore").strip().split(",")
        if len(p) in (2, 3) and all(s.isdigit() for s in p):
            return len(p) - 1
    return 0

canales = contar_canales()
if canales == 0:
    print("No llegan datos. Carga emg_grabar.ino en el ESP32 (921600 baudios) y vuelve a intentar.")
    ser.close()
    sys.exit(1)
print("Sensores:", "flexores y extensores" if canales == 2 else "solo flexores", flush=True)

# ---------- el puerto se lee en segundo plano: guarda cada muestra con la etiqueta actual ----------
actual = {"etiqueta": "reposo", "rep": 0}
filas = 0
seguir = True
candado = threading.Lock()
ultimos = collections.deque(maxlen=10 * 1000)            # ultimos 10 s para la grafica

def lector(w):
    global filas
    while seguir:
        p = ser.readline().decode(errors="ignore").strip().split(",")
        if len(p) == canales + 1 and all(s.isdigit() for s in p):
            w.writerow(p + [actual["etiqueta"], actual["rep"]])
            filas += 1
            with candado:
                ultimos.append([int(v) for v in p[1:]])

grafica = None
if VER_GRAFICA:
    try:
        import matplotlib.pyplot as plt
        plt.ion()
        fig, ax = plt.subplots(figsize=(9, 3.5))
        lineas = [ax.plot([], [], lw=2, color=c, label=n)[0]
                  for c, n in zip(("#2a78d6", "#eb6834"), ("flexores", "extensores"))][:canales]
        ax.set_xlim(-10, 0); ax.set_xlabel("segundos"); ax.set_ylabel("actividad (mV)")
        ax.legend(loc="upper left", frameon=False); ax.grid(color="#e1e0d9")
        fig.tight_layout()
        grafica = (fig, ax, lineas)
        plt.show(block=False)
    except Exception as e:
        print("Sin grafica en vivo:", e)

def dibujar():
    global grafica
    try:
        fig, ax, lineas = grafica
        with candado:
            datos = np.array(ultimos, dtype=float)
        n = len(datos) // 50 * 50
        if n >= 100:
            act = datos[-n:].reshape(-1, 50, canales).std(axis=1)   # variacion en cada bloque de 50 ms
            t = (np.arange(len(act)) - len(act)) * 0.05
            for c, linea in enumerate(lineas):
                linea.set_data(t, act[:, c])
            ax.set_ylim(0, max(50, np.percentile(act, 99) * 1.3))
        ax.set_title(f"{actual['etiqueta']}  {actual['rep'] or ''}", loc="left")
        plt.pause(0.1)
    except Exception as e:                                 # si cierras la ventana, sigue grabando sin grafica
        print("Grafica desactivada:", e)
        grafica = None

def grabar(segundos, etiqueta, rep):
    actual["etiqueta"], actual["rep"] = etiqueta, rep
    fin = time.time() + segundos
    while time.time() < fin:
        if grafica:
            dibujar()
        else:
            time.sleep(0.02)

encabezado = ["t_ms", "mV"] + (["mV_ext"] if canales == 2 else []) + ["etiqueta", "repeticion"]
with open(archivo, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(encabezado)
    ser.reset_input_buffer()
    hilo = threading.Thread(target=lector, args=(w,), daemon=True)
    hilo.start()

    print("Brazo apoyado y mano relajada. Comprobando datos (5 s)...", flush=True)
    grabar(5, "reposo", 0)
    print(f"Datos recibidos en 5 s: {filas} (lo normal son unos 5000)", flush=True)
    if filas == 0:
        print("No llegan datos. Carga emg_grabar.ino en el ESP32 (921600 baudios) y vuelve a intentar.")
        seguir = False
        hilo.join()
        ser.close()
        sys.exit(1)
    for i, clase in enumerate(orden, 1):
        print(f"[{i}/{len(orden)}] reposo", flush=True)
        grabar(T_REPOSO, "reposo", i)
        print(f"\a[{i}/{len(orden)}] >>> DOBLA Y MANTEN: {clase.upper()} <<<", flush=True)
        grabar(T_MOV, clase, i)
    print("Reposo final", flush=True)
    grabar(3, "reposo", 0)

    seguir = False
    hilo.join()

ser.close()
print(f"Listo. {filas} filas guardadas en:\n{archivo}")
