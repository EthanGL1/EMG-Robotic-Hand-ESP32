# modelo_emg_torch.py
# Clasifica movimientos (dedos y puno) a partir de una grabacion EMG usando PyTorch.
#
# Uso:        py modelo_emg_torch.py emg_20261116_142307.csv   (Windows; en Mac: python3 ...)
#             (sin argumentos busca el emg_*.csv mas reciente en datos/datos_originales/)
# Requisitos: py -m pip install torch numpy pandas scipy scikit-learn matplotlib   (Mac: python3 -m pip ...)
#
# Acepta CSV históricos con etiqueta/repeticion y mV o flexores_mV/extensores_mV.
# El formato de adquisición D3/V3 necesita una adaptación revisada; no se remapean etiquetas automáticamente.
#
# Que hace, paso a paso:
#   1) Aísla las filas de reposo y movimiento de cada repetición antes de filtrar.
#   2) Filtra cada segmento aislado y calcula 15 rasgos de movimiento entre 0.5 y 3.0 s después del aviso.
#   3) Entrena un modelo de PyTorch con validacion cruzada sobre vectores por intento.
#      Los pliegues no separan personas ni sesiones independientes.
#   4) Muestra la exactitud frente al azar, la matriz de confusion y la curva de perdida,
#      y guarda el modelo final entrenado con todos los datos.

import sys, os
from pathlib import Path
import numpy as np
import pandas as pd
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
from emg_features import extraer_rasgos_repeticion
from input_schema import normalize_legacy_csv, validate_cv_class_counts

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

# ----------------------------- 1) Leer -----------------------------
if len(sys.argv) > 1:
    archivo = str(Path(sys.argv[1]).expanduser().resolve())
else:
    candidatos = sorted(RAW_DATA_DIR.glob("emg_*.csv"), key=lambda path: path.stat().st_mtime)
    if not candidatos:
        print(f"No encuentro ningun emg_*.csv en {RAW_DATA_DIR}. Uso: python modelo_emg_torch.py ruta/al/archivo.csv"); sys.exit(1)
    archivo = str(candidatos[-1])
print("Usando:", os.path.basename(archivo))
df = pd.read_csv(archivo)
try:
    df, canales_csv = normalize_legacy_csv(df)
except ValueError as exc:
    print(f"Error de esquema CSV: {exc}", file=sys.stderr)
    sys.exit(2)
etiquetas = df.etiqueta.to_numpy()
repeticiones = df.repeticion.to_numpy()
CANALES = {canal: ("flex_" if canal == "mV" else "ext_") for canal in canales_csv}
print("Canales:", ", ".join({"mV": "flexores", "mV_ext": "extensores"}[c] for c in CANALES))

# ----------------------------- 2) Rasgos por intento -----------------------------
RASGOS_CANAL = ["log_rms", "log_rms_rel", "log_wl", "cruces_cero", "cambios_pend", "movilidad", "complejidad",
                "frec_media", "frec_mediana", "banda_20_40", "banda_40_55", "banda_65_100", "banda_100_150",
                "pico_envolvente", "banda_baja"]
NOMBRES_RASGOS = [p + n for p in CANALES.values() for n in RASGOS_CANAL]   # 15 por canal

X, Y = [], []
es_mov = ~pd.Series(etiquetas).str.lower().str.startswith("reposo").to_numpy()
for r in sorted(set(repeticiones[es_mov])):
    idx = np.where((repeticiones == r) & es_mov)[0]
    ridx = np.where((repeticiones == r) & ~es_mov)[0]
    if len(ridx) < 1000 or len(idx) < int(VENTANA[1] * FS):
        continue
    fila = []
    try:
        for c in CANALES:
            fila.extend(extraer_rasgos_repeticion(df[c].to_numpy(float), idx, ridx, VENTANA, FS))
    except ValueError as exc:
        print(f"Se omite la repetición {r}: {exc}")
        continue
    X.append(fila)
    Y.append(etiquetas[idx[0]])
X = np.array(X, dtype=np.float32)
clases = sorted(set(Y))
try:
    validate_cv_class_counts(Y, N_PLIEGUES)
except ValueError as exc:
    print(f"Error de datos de entrenamiento: {exc}", file=sys.stderr)
    sys.exit(2)
y_num = np.array([clases.index(c) for c in Y])    # PyTorch trabaja con numeros: 0, 1, 2...
if X.ndim != 2 or X.shape[0] == 0 or not np.isfinite(X).all():
    print("Error de datos de entrenamiento: no hay una matriz de rasgos bidimensional y finita para entrenar.", file=sys.stderr)
    sys.exit(2)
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
