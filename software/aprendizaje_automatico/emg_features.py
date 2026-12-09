"""Signal filtering and feature extraction isolated to one labeled repetition."""

from __future__ import annotations

import numpy as np
from scipy import signal


FS_DEFAULT = 1000
WINDOW_DEFAULT = (0.5, 3.0)


def preparar(x: np.ndarray, fs: int = FS_DEFAULT) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return band-limited EMG, low-frequency component, and RMS envelope."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or len(x) < 1000:
        raise ValueError("Each signal segment must be one-dimensional and contain at least 1000 samples")

    b, a = signal.butter(4, [20, 150], btype="band", fs=fs)
    y = signal.filtfilt(b, a, x)
    for f0 in (60, 120):
        bn, an = signal.iirnotch(f0, 30, fs=fs)
        y = signal.filtfilt(bn, an, y)
    bl, al = signal.butter(2, [0.5, 5], btype="band", fs=fs)
    lf = signal.filtfilt(bl, al, x)
    env = np.sqrt(signal.filtfilt(np.ones(100) / 100, [1], y**2))
    return y, lf, env


def rasgos(seg: np.ndarray, seg_lf: np.ndarray, seg_env: np.ndarray, rms_reposo: float, fs: int = FS_DEFAULT) -> list[float]:
    """Calculate the existing 15 features for one channel and one trial window."""
    d1 = np.diff(seg)
    d2 = np.diff(d1)
    umbral = 0.1 * np.std(seg)
    rms = np.sqrt(np.mean(seg**2))
    var_seg = np.var(seg)
    var_d1 = np.var(d1)
    if rms <= 0 or rms_reposo <= 0 or var_seg <= 0 or var_d1 <= 0:
        raise ValueError("The trial or its rest baseline has no usable signal variance")

    movilidad = np.sqrt(var_d1 / var_seg)
    f, p = signal.welch(seg, fs=fs, nperseg=min(256, len(seg)))
    m = (f >= 20) & (f <= 150)
    if not np.any(m) or np.sum(p[m]) <= 0:
        raise ValueError("The trial has no power in the configured EMG band")
    acum = np.cumsum(p[m])
    bandas = np.array(
        [np.sum(p[(f >= lo) & (f < hi)]) for lo, hi in ((20, 40), (40, 55), (65, 100), (100, 150))]
    )
    if bandas.sum() <= 0:
        raise ValueError("The trial has no power in the configured feature bands")
    bandas = bandas / bandas.sum()
    return [
        np.log(rms),
        np.log(rms / rms_reposo),
        np.log(np.mean(np.abs(d1))),
        np.mean((seg[:-1] * seg[1:] < 0) & (np.abs(seg[:-1] - seg[1:]) > umbral)),
        np.mean(
            (d1[:-1] * d1[1:] < 0)
            & ((np.abs(d1[:-1]) > umbral * 0.1) | (np.abs(d1[1:]) > umbral * 0.1))
        ),
        movilidad,
        np.sqrt(np.var(d2) / var_d1) / movilidad,
        np.sum(f[m] * p[m]) / np.sum(p[m]),
        f[m][np.searchsorted(acum, acum[-1] / 2)],
        *bandas,
        np.log(np.max(seg_env) / rms_reposo),
        np.log(np.sqrt(np.mean(seg_lf**2))),
    ]


def extraer_rasgos_repeticion(
    senal: np.ndarray,
    indices_movimiento: np.ndarray,
    indices_reposo: np.ndarray,
    ventana: tuple[float, float] = WINDOW_DEFAULT,
    fs: int = FS_DEFAULT,
) -> np.ndarray:
    """Filter only the selected movement/rest rows and extract one trial vector.

    Values outside the two index sets cannot influence the zero-phase filtering,
    preventing adjacent repetitions from sharing filter context across folds.
    """
    senal = np.asarray(senal, dtype=float)
    movimiento = senal[np.asarray(indices_movimiento, dtype=int)]
    reposo = senal[np.asarray(indices_reposo, dtype=int)]
    inicio, fin = (int(round(t * fs)) for t in ventana)
    if inicio < 0 or fin <= inicio or len(movimiento) < fin:
        raise ValueError("The movement segment is shorter than the requested feature window")
    if len(reposo) < 1000:
        raise ValueError("The rest segment must contain at least 1000 samples")

    y, lf, env = preparar(movimiento, fs)
    y_reposo, _, _ = preparar(reposo, fs)
    rms_reposo = float(np.sqrt(np.mean(y_reposo[500:] ** 2)))
    if rms_reposo <= 0:
        raise ValueError("The rest segment has no measurable baseline")
    features = rasgos(y[inicio:fin], lf[inicio:fin], env[inicio:fin], rms_reposo, fs)
    return np.asarray(features, dtype=np.float64)
