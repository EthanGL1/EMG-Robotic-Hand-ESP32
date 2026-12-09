# modelo_emg_torch.py
# Clasifica movimientos (dedos y puno) a partir de una grabacion EMG usando PyTorch.
#
# Uso:        py modelo_emg_torch.py emg_20261116_142307.csv   (Windows; en Mac: python3 ...)
#             (en VS Code con el boton de ejecutar, sin argumentos, usa el emg_*.csv mas reciente de esta carpeta)
# Requisitos: py -m pip install torch numpy pandas scipy scikit-learn matplotlib   (Mac: python3 -m pip ...)
#
# Pensado para grabaciones hechas con grabar_emg_v2.py (un movimiento por repeticion).
# Si el CSV tiene dos canales (columnas mV = flexores y mV_ext = extensores), usa los rasgos de los dos.
#
# Que hace, paso a paso:
#   1) Lee el CSV y filtra la senal: banda 20-150 Hz y quita el ruido de la red (60 y 120 Hz).
#   2) Corta cada intento (de 0.5 a 3.0 s despues del aviso) y calcula 15 rasgos (numeros que resumen la senal).
#   3) Entrena un modelo de PyTorch con validacion cruzada: entrena con unos intentos y evalua con otros
#      que el modelo nunca vio. Asi se mide si el modelo aprende de verdad o solo memoriza.
#   4) Muestra la exactitud frente al azar, la matriz de confusion y la curva de perdida,
#      y guarda el modelo final entrenado con todos los datos.

import sys, os
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import signal
import torch
import torch.nn as nn
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SOFTWARE_DIR = REPOSITORY_ROOT / "software"
if str(SOFTWARE_DIR) not in sys.path:
    sys.path.insert(0, str(SOFTWARE_DIR))
from project_paths import PROCESSED_RESULTS_DIR, RAW_DATA_DIR

# ----------------------------- Configuracion (cambia y experimenta) -----------------------------
MODELO = "lineal"        # "lineal" = regresion logistica | "mlp" = red neuronal con una capa oculta
EPOCAS = 300             # cuantas veces el modelo ve todos los datos de entrenamiento
LR = 0.01                # tasa de aprendizaje: tamano del paso del optimizador
WEIGHT_DECAY = 0.05      # regularizacion: castiga pesos grandes para reducir el sobreajuste
OCULTA = 32              # neuronas de la capa oculta (solo para "mlp")
DROPOUT = 0.3            # apaga al azar ese porcentaje de neuronas al entrenar (solo para "mlp")
N_PLIEGUES = 4           # validacion cruzada: 4 particiones (3 para entrenar, 1 para evaluar)
N_REPETICIONES = 10      # se repite con 10 mezclas distintas para que el resultado sea estable
VENTANA = (0.5, 3.0)     # segundos despues del aviso que se usan de cada intento
SEMILLA = 0              # para que los resultados se puedan repetir
FS = 1000                # muestras por segundo

# ----------------------------- 1) Leer y filtrar -----------------------------
if len(sys.argv) > 1:
    archivo = str(Path(sys.argv[1]).expanduser().resolve())
else:
    candidatos = sorted(RAW_DATA_DIR.glob("emg_*.csv"), key=lambda path: path.stat().st_mtime)
    if not candidatos:
        print(f"No encuentro ningun emg_*.csv en {RAW_DATA_DIR}. Uso: python modelo_emg_torch.py ruta/al/archivo.csv"); sys.exit(1)
    archivo = str(candidatos[-1])
print("Usando:", os.path.basename(archivo))
df = pd.read_csv(archivo)
df = df.rename(columns={"flexores_mV": "mV", "extensores_mV": "mV_ext"})   # tambien acepta el formato emg_dual_*.csv
etiquetas = df.etiqueta.to_numpy()
repeticiones = df.repeticion.to_numpy()
CANALES = {"mV": "flex_"}                          # columna del CSV -> prefijo de sus rasgos
if "mV_ext" in df.columns and df.mV_ext.notna().all():
    CANALES["mV_ext"] = "ext_"                     # segundo sensor (extensores)
print("Canales:", ", ".join({"mV": "flexores", "mV_ext": "extensores"}[c] for c in CANALES))

def preparar(x):
    # Pasabanda 20-150 Hz: deja la parte de la senal donde esta la actividad muscular
    b, a = signal.butter(4, [20, 150], btype="band", fs=FS)
    y = signal.filtfilt(b, a, x)
    # Filtros notch: quitan la interferencia de la red electrica (60 Hz en Ecuador) y su armonico
    for f0 in (60, 120):
        bn, an = signal.iirnotch(f0, 30, fs=FS)
        y = signal.filtfilt(bn, an, y)
    # Banda baja 0.5-5 Hz: movimientos lentos del electrodo y del tendon (tambien aportan informacion)
    bl, al = signal.butter(2, [0.5, 5], btype="band", fs=FS)
    lf = signal.filtfilt(bl, al, x)
    # Envolvente: valor RMS movil de 100 ms (cuanta actividad hay en cada momento)
    env = np.sqrt(signal.filtfilt(np.ones(100) / 100, [1], y ** 2))
    return y, lf, env

senales = {c: preparar(df[c].to_numpy(float)) for c in CANALES}

# ----------------------------- 2) Rasgos por intento -----------------------------
def rasgos(seg, seg_lf, seg_env, rms_reposo):
    d1 = np.diff(seg); d2 = np.diff(d1)
    umbral = 0.1 * np.std(seg)
    rms = np.sqrt(np.mean(seg ** 2))
    movilidad = np.sqrt(np.var(d1) / np.var(seg))
    f, p = signal.welch(seg, fs=FS, nperseg=256)
    m = (f >= 20) & (f <= 150)
    acum = np.cumsum(p[m])
    bandas = np.array([np.sum(p[(f >= lo) & (f < hi)]) for lo, hi in ((20, 40), (40, 55), (65, 100), (100, 150))])
    bandas = bandas / bandas.sum()
    return [
        np.log(rms),                                   # amplitud (log del RMS)
        np.log(rms / rms_reposo),                      # amplitud relativa al reposo previo
        np.log(np.mean(np.abs(d1))),                   # longitud de onda: cuanto "se mueve" la senal
        np.mean((seg[:-1] * seg[1:] < 0) & (np.abs(seg[:-1] - seg[1:]) > umbral)),   # cruces por cero
        np.mean((d1[:-1] * d1[1:] < 0) & ((np.abs(d1[:-1]) > umbral * 0.1) | (np.abs(d1[1:]) > umbral * 0.1))),  # cambios de pendiente
        movilidad,                                     # Hjorth: frecuencia "promedio"
        np.sqrt(np.var(d2) / np.var(d1)) / movilidad,  # Hjorth: complejidad de la forma
        np.sum(f[m] * p[m]) / np.sum(p[m]),            # frecuencia media
        f[m][np.searchsorted(acum, acum[-1] / 2)],     # frecuencia mediana
        *bandas,                                       # reparto de la potencia en 4 bandas
        np.log(np.max(seg_env) / rms_reposo),          # pico de la envolvente
        np.log(np.sqrt(np.mean(seg_lf ** 2))),         # energia de la banda baja
    ]

RASGOS_CANAL = ["log_rms", "log_rms_rel", "log_wl", "cruces_cero", "cambios_pend", "movilidad", "complejidad",
                "frec_media", "frec_mediana", "banda_20_40", "banda_40_55", "banda_65_100", "banda_100_150",
                "pico_envolvente", "banda_baja"]
NOMBRES_RASGOS = [p + n for p in CANALES.values() for n in RASGOS_CANAL]   # 15 por canal

X, Y = [], []
es_mov = ~pd.Series(etiquetas).str.startswith("reposo").to_numpy()
for r in sorted(set(repeticiones[es_mov])):
    idx = np.where((repeticiones == r) & es_mov)[0]
    ridx = np.where((repeticiones == r) & ~es_mov)[0]
    if len(ridx) < 1000:
        continue
    i0 = idx[0]
    w = slice(i0 + int(VENTANA[0] * FS), i0 + int(VENTANA[1] * FS))
    fila = []
    for c in CANALES:                                  # rasgos de cada canal, uno detras de otro
        y, lf, env = senales[c]
        rms_reposo = np.sqrt(np.mean(y[ridx[0] + 500:ridx[-1]] ** 2))
        fila += rasgos(y[w], lf[w], env[w], rms_reposo)
    X.append(fila)
    Y.append(etiquetas[i0])
X = np.array(X, dtype=np.float32)
clases = sorted(set(Y))
y_num = np.array([clases.index(c) for c in Y])    # PyTorch trabaja con numeros: 0, 1, 2...
print(f"{len(X)} intentos, {X.shape[1]} rasgos, clases: {clases}")

# ----------------------------- 3) Modelos de PyTorch -----------------------------
class ModeloLineal(nn.Module):
    """Regresion logistica: una sola capa lineal. Es el modelo que use en el analisis."""
    def __init__(self, n_entradas, n_clases):
        super().__init__()
        self.capa = nn.Linear(n_entradas, n_clases)
    def forward(self, x):
        return self.capa(x)          # devuelve "logits"; el softmax va dentro de CrossEntropyLoss

class MLP(nn.Module):
    """Red neuronal pequena: capa oculta + ReLU + dropout + capa de salida."""
    def __init__(self, n_entradas, n_clases):
        super().__init__()
        self.red = nn.Sequential(
            nn.Linear(n_entradas, OCULTA), nn.ReLU(), nn.Dropout(DROPOUT),
            nn.Linear(OCULTA, n_clases))
    def forward(self, x):
        return self.red(x)

def crear_modelo(n_entradas, n_clases):
    return MLP(n_entradas, n_clases) if MODELO == "mlp" else ModeloLineal(n_entradas, n_clases)

def entrenar(X_tr, y_tr, semilla):
    torch.manual_seed(semilla)
    modelo = crear_modelo(X_tr.shape[1], len(clases))
    optimizador = torch.optim.Adam(modelo.parameters(), lr=LR, weight_decay=WEIGHT_DECAY)
    funcion_perdida = nn.CrossEntropyLoss()
    Xt = torch.tensor(X_tr)                       # tensores: los "arreglos" de PyTorch
    yt = torch.tensor(y_tr, dtype=torch.long)
    historial = []
    for epoca in range(EPOCAS):
        modelo.train()                            # modo entrenamiento (activa el dropout)
        optimizador.zero_grad()                   # borra los gradientes del paso anterior
        perdida = funcion_perdida(modelo(Xt), yt) # 1) predice y mide el error
        perdida.backward()                        # 2) calcula los gradientes (retropropagacion)
        optimizador.step()                        # 3) ajusta los pesos para reducir el error
        historial.append(perdida.item())
    return modelo, historial

def predecir(modelo, X_):
    modelo.eval()                                 # modo evaluacion (apaga el dropout)
    with torch.no_grad():                         # no hace falta calcular gradientes
        return modelo(torch.tensor(X_)).argmax(dim=1).numpy()

# Validacion cruzada SIN fuga de datos: la estandarizacion se calcula solo con los datos de entrenamiento
cv = RepeatedStratifiedKFold(n_splits=N_PLIEGUES, n_repeats=N_REPETICIONES, random_state=SEMILLA)
acc_test, acc_train = [], []
matriz = np.zeros((len(clases), len(clases)))
historial_ejemplo = None
for k, (i_tr, i_te) in enumerate(cv.split(X, y_num)):
    media, desv = X[i_tr].mean(0), X[i_tr].std(0) + 1e-8
    X_tr, X_te = (X[i_tr] - media) / desv, (X[i_te] - media) / desv
    modelo, historial = entrenar(X_tr, y_num[i_tr], SEMILLA + k)
    acc_train.append(np.mean(predecir(modelo, X_tr) == y_num[i_tr]))
    pred = predecir(modelo, X_te)
    acc_test.append(np.mean(pred == y_num[i_te]))
    matriz += confusion_matrix(y_num[i_te], pred, labels=range(len(clases)))
    if historial_ejemplo is None:
        historial_ejemplo = historial

azar = 1 / len(clases)
print(f"\nModelo: {MODELO}")
print(f"Exactitud en datos nuevos (prueba):  {np.mean(acc_test) * 100:.1f} % +/- {np.std(acc_test) * 100:.1f}")
print(f"Exactitud en datos de entrenamiento: {np.mean(acc_train) * 100:.1f} %  (si es mucho mayor que la de prueba, hay sobreajuste)")
print(f"Azar: {azar * 100:.1f} %")
matriz_pct = matriz / matriz.sum(1, keepdims=True) * 100
print("\nMatriz de confusion (filas = real, columnas = predicho, % de cada fila):")
print(pd.DataFrame(matriz_pct.round(0).astype(int), index=clases, columns=clases))

# ----------------------------- 4) Graficas y modelo final -----------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.3))
a1.plot(historial_ejemplo, color="#2a78d6", lw=2)
a1.set_title("Curva de perdida (un pliegue)", loc="left"); a1.set_xlabel("Epoca"); a1.set_ylabel("Perdida (entropia cruzada)")
a1.grid(color="#e1e0d9", lw=1); a1.spines[["top", "right"]].set_visible(False)
im = a2.imshow(matriz_pct, cmap="Blues", vmin=0, vmax=100)
a2.set_xticks(range(len(clases)), clases, rotation=30, ha="right"); a2.set_yticks(range(len(clases)), clases)
for i in range(len(clases)):
    for j in range(len(clases)):
        a2.text(j, i, f"{matriz_pct[i, j]:.0f}", ha="center", va="center", fontsize=9,
                color="white" if matriz_pct[i, j] >= 50 else "#0b0b0b")
a2.set_title(f"Matriz de confusion, {MODELO} ({np.mean(acc_test) * 100:.0f} % vs azar {azar * 100:.0f} %)", loc="left")
a2.set_xlabel("Predicho"); a2.set_ylabel("Real")
fig.tight_layout()
PROCESSED_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
salida = str(PROCESSED_RESULTS_DIR / Path(archivo).stem)
fig.savefig(salida + f"_resultado_{MODELO}.png", dpi=150)

# Modelo final con TODOS los datos (para usarlo despues); se guarda con la estandarizacion y las clases
media, desv = X.mean(0), X.std(0) + 1e-8
modelo_final, _ = entrenar((X - media) / desv, y_num, SEMILLA)
torch.save({"estado": modelo_final.state_dict(), "tipo": MODELO, "media": media, "desv": desv,
            "clases": clases, "rasgos": NOMBRES_RASGOS}, salida + f"_modelo_{MODELO}.pt")
print(f"\nGuardado: {os.path.basename(salida)}_resultado_{MODELO}.png y {os.path.basename(salida)}_modelo_{MODELO}.pt")
plt.show()
