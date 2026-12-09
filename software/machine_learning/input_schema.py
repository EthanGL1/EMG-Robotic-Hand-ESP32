"""Validation for the historical CSV schema accepted by the offline trainer."""

from __future__ import annotations

from collections import Counter
from typing import Iterable

import numpy as np
import pandas as pd


D3_V3_COLUMNS = frozenset({"movement", "repetition", "emg1_mV", "emg2_mV"})


def normalize_legacy_csv(frame):
    """Validate and normalize the supported historical one/two-channel CSVs.

    D3/V3 labels and repetition semantics are intentionally not guessed or
    relabeled. A reviewed adapter is required before that format can be trained.
    """
    columns = set(frame.columns)
    if D3_V3_COLUMNS <= columns:
        raise ValueError(
            "CSV D3/V3 no compatible con este entrenador (movement, repetition, "
            "emg1_mV, emg2_mV). Se requieren las columnas históricas etiqueta y "
            "repeticion, más mV o el par flexores_mV/extensores_mV. No se convierten "
            "automáticamente las etiquetas ni las repeticiones; use un CSV histórico "
            "compatible o una adaptación revisada explícitamente."
        )

    required_metadata = {"etiqueta", "repeticion"}
    missing_metadata = sorted(required_metadata - columns)
    if missing_metadata:
        raise ValueError(
            "Faltan columnas requeridas por el formato histórico: "
            + ", ".join(missing_metadata)
            + ". Se necesitan etiqueta y repeticion."
        )

    has_flexores = "flexores_mV" in columns
    has_extensores = "extensores_mV" in columns
    if has_flexores != has_extensores:
        raise ValueError("El formato dual requiere ambas columnas flexores_mV y extensores_mV.")
    if has_flexores:
        if "mV" in columns or "mV_ext" in columns:
            raise ValueError("El CSV combina nombres de canal históricos incompatibles; revise sus encabezados.")
        frame = frame.rename(columns={"flexores_mV": "mV", "extensores_mV": "mV_ext"})
        columns = set(frame.columns)

    if "mV" not in columns:
        raise ValueError(
            "Falta la señal mV. Use mV para un canal o flexores_mV y "
            "extensores_mV para dos canales."
        )
    if frame.empty:
        raise ValueError("El CSV no contiene filas de señal.")
    if frame["etiqueta"].isna().any() or frame["repeticion"].isna().any():
        raise ValueError("etiqueta y repeticion deben estar completos en todas las filas.")
    labels = frame["etiqueta"].astype(str).str.strip()
    if labels.eq("").any():
        raise ValueError("etiqueta contiene valores vacíos.")

    movement_mask = ~labels.str.lower().str.startswith("reposo")
    movements = frame.loc[movement_mask, ["repeticion"]].copy()
    movements["etiqueta"] = labels.loc[movement_mask]
    labels_per_repetition = movements.groupby("repeticion", sort=False)["etiqueta"].nunique()
    ambiguous = labels_per_repetition[labels_per_repetition > 1]
    if not ambiguous.empty:
        examples = ", ".join(str(value) for value in ambiguous.index[:5])
        raise ValueError(
            "Cada valor de repeticion debe identificar un solo movimiento; "
            f"hay IDs asociados a varias etiquetas (por ejemplo: {examples})."
        )

    channels = ["mV"]
    if "mV_ext" in columns:
        channels.append("mV_ext")
    for channel in channels:
        values = pd.to_numeric(frame[channel], errors="coerce")
        if values.isna().any() or not np.isfinite(values.to_numpy(dtype=float)).all():
            raise ValueError(f"{channel} contiene valores no numéricos, faltantes o infinitos.")
        frame[channel] = values
    return frame, channels


def validate_cv_class_counts(labels: Iterable[str], n_splits: int) -> None:
    """Fail early unless every class can appear in each stratified test fold."""
    counts = Counter(labels)
    if not counts:
        raise ValueError("No se extrajeron intentos válidos; revise etiquetas, longitudes y señal de cada repetición.")
    if len(counts) < 2:
        raise ValueError("Se requieren al menos dos clases de movimiento para entrenar el clasificador.")
    insufficient = {label: count for label, count in counts.items() if count < n_splits}
    if insufficient:
        details = ", ".join(f"{label}: {count}" for label, count in sorted(insufficient.items()))
        raise ValueError(
            f"Validación cruzada de {n_splits} pliegues requiere al menos {n_splits} "
            f"repeticiones válidas por clase; insuficientes: {details}."
        )
