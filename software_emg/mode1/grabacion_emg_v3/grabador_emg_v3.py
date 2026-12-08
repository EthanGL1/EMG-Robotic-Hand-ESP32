"""Grabador EMG dual V3 para ESP32-S Dev Module.

Propósito: adquisición y exportación etiquetada de dos canales AD8232.
No clasifica movimientos ni controla servomotores. Puede leer el protocolo
V3 y el formato CSV legado de tres columnas producido por emg_grabar.ino.

Ejecución intencional: importar este módulo no abre puertos ni crea archivos.
Use el intérprete Python del entorno elegido para este proyecto; sin argumentos detecta un adaptador serial disponible o solicita seleccionar uno, y pide un ID seudónimo.
"""

from __future__ import annotations

import argparse
import csv
from importlib.metadata import PackageNotFoundError, version as distribution_version
import json
import math
import queue
import random
import re
import sys
import threading
import time
import uuid
from collections import Counter, deque
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_OUTPUT = SCRIPT_DIR.parent / "grabaciones" / "raw"
MODE1_APP_VERSION = "3.2.0"
MODE1_DEPENDENCIES = ("numpy", "scipy", "matplotlib", "pyserial")
TARGET_SAMPLE_RATE_HZ = 1000
DEFAULT_BAUD = 921600
ADC_MAX = 4095
UINT32_MAX = 0xFFFFFFFF
UINT64_MAX = 0xFFFFFFFFFFFFFFFF
TIMESTAMP_GAP_US = 1500
QUALITY_RAIL_MARGIN = 4
SAMPLE_RATE_TOLERANCE = 0.05
SAMPLE_RATE_MIN_INTERVALS = 50
SAMPLE_RATE_WINDOW_INTERVALS = 250
COMPLETION_MIN_COVERAGE = 0.95
COMPLETION_TIME_TOLERANCE_S = 1e-6
SERIAL_TIMEOUT_S = 2.0
PLOT_WINDOW_SECONDS = 5.0
PLOT_MAX_SAMPLES = int(TARGET_SAMPLE_RATE_HZ * PLOT_WINDOW_SECONDS * 1.5)
FILTER_ORDER = 2
FILTER_BANDPASS_HZ = (20.0, 450.0)
FILTER_NOTCH_HZ = 60.0
FILTER_NOTCH_Q = 30.0
RMS_WINDOW_SAMPLES = 150
FILTER_WARMUP_SAMPLES = 250


def installed_dependency_versions() -> dict[str, str | None]:
    """Return exact installed direct dependency versions for session provenance."""
    versions: dict[str, str | None] = {}
    for package in MODE1_DEPENDENCIES:
        try:
            versions[package] = distribution_version(package)
        except PackageNotFoundError:
            versions[package] = None
    return versions
CLASS_IDS = {
    "reposo": 0,
    "pulgar": 1,
    "indice": 2,
    "medio": 3,
    "anular": 4,
    "menique": 5,
    "puno": 6,
    "extension": 7,
}

MOVEMENTS = ("pulgar", "indice", "medio", "anular", "menique", "puno", "extension")
CSV_FIELDS = (
    "participant_id",
    "session_id",
    "trial_id",
    "sample_index",
    "timestamp_us",
    "time_from_start_s",
    "phase_elapsed_s",
    "global_trial_index",
    "class_id",
    "emg1_raw",
    "emg1_mV",
    "emg2_raw",
    "emg2_mV",
    "channel_skew_us",
    "firmware_deadline_misses",
    "protocol_version",
    "movement",
    "phase",
    "repetition",
    "phase_duration_s",
    "emg1_filtered_mV",
    "emg2_filtered_mV",
    "emg1_rms_mV",
    "emg2_rms_mV",
    "activation_flexors",
    "activation_extensors",
    "activation_state",
    "processing_quality",
    "processing_time_ms",
    "movement_label_source",
    "model_prediction",
    "data_integrity",
    "device_interval_us",
    "device_jitter_us",
    "effective_sample_rate_hz",
    "host_interarrival_ms",
    "host_jitter_rms_ms",
    "signal_quality",
)


class ProtocolError(ValueError):
    """Una línea serial no cumple el formato o checksum esperado."""

    def __init__(self, message: str, code: str = "invalid_frame") -> None:
        super().__init__(message)
        self.code = code


@dataclass(frozen=True)
class Sample:
    sample_index: int
    timestamp_us: int
    emg1_raw: int | None
    emg1_mV: float
    emg2_raw: int | None
    emg2_mV: float
    channel_skew_us: int | None
    deadline_misses: int
    protocol_version: str


@dataclass(frozen=True)
class Phase:
    movement: str
    phase: str
    repetition: int
    trial_id: str | int
    duration_s: float


@dataclass(frozen=True)
class ProcessedSample:
    emg1_filtered_mV: float | None
    emg2_filtered_mV: float | None
    emg1_rms_mV: float | None
    emg2_rms_mV: float | None
    activation_flexors: str
    activation_extensors: str
    activation_state: str
    processing_quality: str
    processing_time_ms: float


class RmsWindow:
    """RMS of a trailing fixed-length window; never pads missing samples."""

    def __init__(self, window_size: int = RMS_WINDOW_SAMPLES) -> None:
        if int(window_size) < 1:
            raise ValueError("window_size debe ser al menos 1")
        self.window_size = int(window_size)
        self.values: deque[float] = deque()
        self.sum_squares = 0.0

    def update(self, value: float) -> float | None:
        current = float(value)
        if not math.isfinite(current):
            self.clear()
            return None
        if len(self.values) == self.window_size:
            removed = self.values.popleft()
            self.sum_squares -= removed * removed
        self.values.append(current)
        self.sum_squares += current * current
        if len(self.values) < self.window_size:
            return None
        return math.sqrt(max(0.0, self.sum_squares / self.window_size))

    def clear(self) -> None:
        self.values.clear()
        self.sum_squares = 0.0


class HysteresisThreshold:
    """Rest-baseline threshold with mean+3σ activation and mean+1.5σ release."""

    def __init__(self, calibration_min_samples: int = 1) -> None:
        if int(calibration_min_samples) < 1:
            raise ValueError("calibration_min_samples debe ser al menos 1")
        self.calibration_min_samples = int(calibration_min_samples)
        self.rest_mean: float | None = None
        self.rest_std: float | None = None
        self.activation_threshold: float | None = None
        self.release_threshold: float | None = None
        self.active = False

    @property
    def calibrated(self) -> bool:
        return self.activation_threshold is not None and self.release_threshold is not None

    def calibrate(self, rest_rms_values: Iterable[float]) -> None:
        self.rest_mean = self.rest_std = None
        self.activation_threshold = self.release_threshold = None
        self.active = False
        values = [float(value) for value in rest_rms_values if math.isfinite(float(value))]
        if len(values) < self.calibration_min_samples:
            raise ValueError(
                f"calibración insuficiente: se requieren {self.calibration_min_samples} muestras RMS"
            )
        self.rest_mean = sum(values) / len(values)
        variance = sum((value - self.rest_mean) ** 2 for value in values) / len(values)
        self.rest_std = math.sqrt(max(0.0, variance))
        if self.rest_mean <= 1e-6:
            self.rest_mean = self.rest_std = None
            raise ValueError("baseline de reposo cercano a cero; revisa señal y electrodos")
        if self.rest_std <= max(1e-9, abs(self.rest_mean) * 1e-6):
            self.rest_mean = self.rest_std = None
            raise ValueError("baseline plano sin variación; no se habilita la detección")
        self.activation_threshold = self.rest_mean + 3.0 * self.rest_std
        self.release_threshold = self.rest_mean + 1.5 * self.rest_std
        self.active = False

    def update(self, value: float) -> str | None:
        if not self.calibrated:
            return None
        current = float(value)
        if not math.isfinite(current):
            return "sin_calibrar"
        if self.active:
            if current <= self.release_threshold:
                self.active = False
        elif current >= self.activation_threshold:
            self.active = True
        return "activo" if self.active else "reposo"

    def reset_state(self) -> None:
        self.active = False


class SignalProcessor:
    """Causal two-channel bandpass/notch processing and rolling RMS."""

    _DISCONTINUITY_MARKERS = (
        "sequence_gap",
        "sequence_non_monotonic",
        "esp32_restart",
        "timestamp_gap",
        "timestamp_non_monotonic",
        "host_queue_drop",
    )

    def __init__(
        self,
        sample_rate_hz: float = TARGET_SAMPLE_RATE_HZ,
        bandpass_hz: tuple[float, float] = FILTER_BANDPASS_HZ,
        notch_hz: float = FILTER_NOTCH_HZ,
        notch_q: float = FILTER_NOTCH_Q,
        rms_window_samples: int = RMS_WINDOW_SAMPLES,
        calibration_samples: int = 10000,
        calibration_phase_expected_samples: int | None = None,
        calibration_min_samples: int = 1000,
        filter_warmup_samples: int = FILTER_WARMUP_SAMPLES,
    ) -> None:
        self.sample_rate_hz = float(sample_rate_hz)
        self.bandpass_hz = (float(bandpass_hz[0]), float(bandpass_hz[1]))
        self.notch_hz = float(notch_hz)
        self.notch_q = float(notch_q)
        if self.sample_rate_hz <= 2 * self.bandpass_hz[1]:
            raise ValueError("La frecuencia de muestreo debe ser mayor que dos veces el corte superior")
        if not (0 < self.bandpass_hz[0] < self.bandpass_hz[1] < self.sample_rate_hz / 2):
            raise ValueError("La banda pasante debe quedar dentro de Nyquist")
        if not (0 < self.notch_hz < self.sample_rate_hz / 2):
            raise ValueError("La frecuencia notch debe quedar dentro de Nyquist")
        if int(rms_window_samples) < 1 or int(calibration_samples) < 1:
            raise ValueError("La ventana RMS y la calibración deben ser positivas")
        if int(filter_warmup_samples) < 0:
            raise ValueError("filter_warmup_samples no puede ser negativo")
        from scipy import signal
        import numpy as np

        self._signal = signal
        self._np = np
        bandpass = signal.butter(
            FILTER_ORDER,
            self.bandpass_hz,
            btype="bandpass",
            fs=self.sample_rate_hz,
            output="sos",
        )
        notch_b, notch_a = signal.iirnotch(self.notch_hz, self.notch_q, fs=self.sample_rate_hz)
        notch = signal.tf2sos(notch_b, notch_a)
        self.sos = np.vstack((notch, bandpass))
        self.zi = [None, None]
        self.rms = [RmsWindow(rms_window_samples), RmsWindow(rms_window_samples)]
        self.detectors = [
            HysteresisThreshold(calibration_min_samples),
            HysteresisThreshold(calibration_min_samples),
        ]
        self.calibration_samples = int(calibration_samples)
        self.calibration_phase_expected_samples = (
            self.calibration_samples if calibration_phase_expected_samples is None
            else int(calibration_phase_expected_samples)
        )
        self.calibration_min_samples = int(calibration_min_samples)
        self.calibration_values: list[list[float]] = [[], []]
        self.calibration_started = False
        self.calibration_finished = False
        self.calibration_finalized = False
        self.calibration_errors: list[str | None] = [None, None]
        self.filter_warmup_samples = int(filter_warmup_samples)
        self.samples_after_reset = [0, 0]

    def filter_config(self) -> dict[str, Any]:
        return {
            "sample_rate_hz": self.sample_rate_hz,
            "bandpass_hz": list(self.bandpass_hz),
            "bandpass_type": "Butterworth",
            "bandpass_order": FILTER_ORDER,
            "notch_hz": self.notch_hz,
            "notch_q": self.notch_q,
            "phase_mode": "causal",
            "rms_window_samples": self.rms[0].window_size,
            "rms_window_ms_nominal": 1000.0 * self.rms[0].window_size / self.sample_rate_hz,
            "rms_mode": "trailing",
            "calibration_phase_expected_samples": self.calibration_phase_expected_samples,
            "calibration_baseline_target_samples_per_channel": self.calibration_samples,
            "filter_warmup_samples": self.filter_warmup_samples,
            "sample_interpolation": False,
        }

    def _reset_channel(self, index: int) -> None:
        self.zi[index] = None
        self.rms[index].clear()
        self.detectors[index].reset_state()
        self.samples_after_reset[index] = 0

    def reset(self) -> None:
        self._reset_channel(0)
        self._reset_channel(1)

    def _filter_value(self, index: int, value: float) -> float:
        if self.zi[index] is None:
            self.zi[index] = self._signal.sosfilt_zi(self.sos) * value
        filtered, self.zi[index] = self._signal.sosfilt(
            self.sos, self._np.asarray([value], dtype=float), zi=self.zi[index]
        )
        return float(filtered[0])

    def _finish_calibration(self) -> bool:
        if self.calibration_finalized:
            return True
        for index, (detector, values) in enumerate(zip(self.detectors, self.calibration_values)):
            if detector.calibrated:
                continue
            if len(values) < self.calibration_min_samples:
                self.calibration_errors[index] = (
                    f"calibración insuficiente: {len(values)} muestras válidas; "
                    f"se requieren {self.calibration_min_samples}"
                )
                continue
            try:
                detector.calibrate(values)
                self.calibration_errors[index] = None
            except ValueError as exc:
                self.calibration_errors[index] = str(exc)
        self.calibration_finalized = True
        self.calibration_finished = all(detector.calibrated for detector in self.detectors)
        return True

    def _channel_is_rail(self, raw_value: int | None) -> bool:
        return raw_value is not None and (
            raw_value <= QUALITY_RAIL_MARGIN or raw_value >= ADC_MAX - QUALITY_RAIL_MARGIN
        )

    def process(self, sample: Sample, phase: Phase | None = None, quality_flags: str = "ok") -> ProcessedSample:
        started = time.perf_counter()
        flags: list[str] = []
        quality_tokens = set(str(quality_flags).split(";"))
        discontinuity = any(token in quality_tokens for token in self._DISCONTINUITY_MARKERS)
        if discontinuity:
            self.reset()
            if phase is not None and phase.phase == "calibration_rest":
                self.calibration_values = [[], []]
            flags.append("filter_reset_discontinuity")
        if "sample_rate_unvalidated" in quality_tokens or "sample_rate_out_of_range" in quality_tokens:
            self.reset()
            flags.append("sample_rate_unvalidated")
            return ProcessedSample(
                None, None, None, None, "calentamiento", "calentamiento",
                "senal_no_disponible", ";".join(flags),
                (time.perf_counter() - started) * 1000.0,
            )
        if phase is not None and phase.phase == "calibration_rest":
            self.calibration_started = True
        elif self.calibration_started and not self.calibration_finalized:
            self._finish_calibration()

        raw_values = (sample.emg1_raw, sample.emg2_raw)
        mV_values = (sample.emg1_mV, sample.emg2_mV)
        filtered: list[float | None] = [None, None]
        rms_values: list[float | None] = [None, None]
        activation: list[str] = ["sin_calibrar", "sin_calibrar"]
        channel_rails = [self._channel_is_rail(raw_values[0]), self._channel_is_rail(raw_values[1])]
        for channel_index in range(2):
            channel_number = channel_index + 1
            flatline = f"flatline_emg{channel_number}" in quality_tokens
            rail_flag = f"adc_near_rail_emg{channel_number}" in quality_tokens
            invalid_channel = channel_rails[channel_index] or rail_flag or flatline
            if invalid_channel:
                self._reset_channel(channel_index)
                if phase is not None and phase.phase == "calibration_rest":
                    self.calibration_values[channel_index].clear()
                if channel_rails[channel_index] or rail_flag:
                    flags.append(f"adc_near_rail_emg{channel_number}")
                if flatline:
                    flags.append(f"flatline_emg{channel_number}")
                activation[channel_index] = "calidad_no_valida"
                continue
            value = float(mV_values[channel_index])
            if not math.isfinite(value):
                self._reset_channel(channel_index)
                flags.append(f"non_finite_emg{channel_index + 1}")
                activation[channel_index] = "calidad_no_valida"
                continue
            filtered_value = self._filter_value(channel_index, value)
            filtered[channel_index] = filtered_value
            rms_value = self.rms[channel_index].update(filtered_value)
            rms_values[channel_index] = rms_value
            if self.samples_after_reset[channel_index] < self.filter_warmup_samples:
                flags.append(f"filter_warmup_emg{channel_index + 1}")
            if (
                phase is not None
                and phase.phase == "calibration_rest"
                and rms_value is not None
                and not channel_rails[channel_index]
                and not discontinuity
                and self.samples_after_reset[channel_index] >= self.filter_warmup_samples
                and len(self.calibration_values[channel_index]) < self.calibration_samples
                and not any(token in quality_tokens for token in self._DISCONTINUITY_MARKERS)
            ):
                self.calibration_values[channel_index].append(rms_value)
            if self.detectors[channel_index].calibrated and self.samples_after_reset[channel_index] < self.filter_warmup_samples:
                activation[channel_index] = "calentamiento"
            elif rms_value is not None and self.detectors[channel_index].calibrated:
                state = self.detectors[channel_index].update(rms_value)
                activation[channel_index] = state or "sin_calibrar"
            if rms_value is not None and not self.detectors[channel_index].calibrated:
                activation[channel_index] = "sin_calibrar"
            self.samples_after_reset[channel_index] += 1
        if self.calibration_started and not self.calibration_finished and phase is not None and phase.phase != "calibration_rest":
            if not self._finish_calibration():
                flags.append("calibration_insufficient")
        if self.calibration_finalized:
            for index, error in enumerate(self.calibration_errors, start=1):
                if error:
                    flags.append(f"calibration_rejected_emg{index}")
        if any(state in ("calidad_no_valida", "calentamiento") for state in activation):
            overall = "senal_no_disponible"
        elif activation[0] == "activo" and activation[1] == "activo":
            overall = "flexores_extensores_activos"
        elif activation[0] == "activo":
            overall = "flexores_activos"
        elif activation[1] == "activo":
            overall = "extensores_activos"
        elif activation[0] == "sin_calibrar" or activation[1] == "sin_calibrar":
            overall = "sin_calibrar"
        else:
            overall = "reposo"
        return ProcessedSample(
            emg1_filtered_mV=filtered[0],
            emg2_filtered_mV=filtered[1],
            emg1_rms_mV=rms_values[0],
            emg2_rms_mV=rms_values[1],
            activation_flexors=activation[0],
            activation_extensors=activation[1],
            activation_state=overall,
            processing_quality=";".join(dict.fromkeys(flags)) if flags else "ok",
            processing_time_ms=(time.perf_counter() - started) * 1000.0,
        )

    def calibration_metadata(self) -> dict[str, Any]:
        return {
            "complete": self.calibration_finished,
            "finalized": self.calibration_finalized,
            "minimum_rest_rms_samples_per_channel": self.calibration_min_samples,
            "baseline_samples_collected": [len(values) for values in self.calibration_values],
            "channel_errors": {
                "emg1_flexor": self.calibration_errors[0],
                "emg2_extensor": self.calibration_errors[1],
            },
            "channels": {
                "emg1_flexor": {
                    "rest_mean_rms_mV": self.detectors[0].rest_mean,
                    "rest_std_rms_mV": self.detectors[0].rest_std,
                    "activation_threshold_mV": self.detectors[0].activation_threshold,
                    "release_threshold_mV": self.detectors[0].release_threshold,
                },
                "emg2_extensor": {
                    "rest_mean_rms_mV": self.detectors[1].rest_mean,
                    "rest_std_rms_mV": self.detectors[1].rest_std,
                    "activation_threshold_mV": self.detectors[1].activation_threshold,
                    "release_threshold_mV": self.detectors[1].release_threshold,
                },
            },
        }


def crc16_ccitt_false(data: bytes) -> int:
    """CRC-16/CCITT-FALSE: poly 0x1021, init 0xFFFF, xorout 0."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def build_v3_line(
    seq: int,
    timestamp_us: int,
    raw1: int,
    mv1: float,
    raw2: int,
    mv2: float,
    channel_skew_us: int,
    deadline_misses: int,
) -> str:
    """Construye una trama V3 para pruebas y simuladores de protocolo."""
    values = (seq, timestamp_us, raw1, raw2, channel_skew_us, deadline_misses)
    if any(int(value) < 0 for value in values):
        raise ValueError("Los contadores, marcas de tiempo y lecturas ADC no pueden ser negativos")
    if not (math.isfinite(float(mv1)) and math.isfinite(float(mv2))):
        raise ValueError("Las lecturas en mV deben ser finitas")
    payload = f"D3,{int(seq)},{int(timestamp_us)},{int(raw1)},{float(mv1):.1f},{int(raw2)},{float(mv2):.1f},{int(channel_skew_us)},{int(deadline_misses)}"
    return f"{payload},{crc16_ccitt_false(payload.encode('ascii')):04X}"


def parse_serial_line(line: str | bytes, fallback_sequence: int = 0) -> Sample:
    """Parsea V3 o el formato legado `t_ms,flex_mV,ext_mV` sin perder mV."""
    if isinstance(line, bytes):
        try:
            line = line.decode("ascii")
        except UnicodeDecodeError as exc:
            raise ProtocolError("La trama no es ASCII", "encoding") from exc
    text = line.strip()
    if not text or text.startswith("#"):
        raise ProtocolError("Línea vacía o comentario, no es una muestra", "empty")
    parts = text.split(",")
    if parts[0] == "D3":
        if len(parts) != 10:
            raise ProtocolError(f"Trama D3 incompleta: se esperaban 10 columnas y llegaron {len(parts)}", "structure")
        payload = ",".join(parts[:-1])
        try:
            received_crc = int(parts[-1], 16)
        except ValueError as exc:
            raise ProtocolError("CRC hexadecimal inválido", "crc_format") from exc
        if received_crc != crc16_ccitt_false(payload.encode("ascii")):
            raise ProtocolError("CRC incorrecto", "crc")
        try:
            seq = int(parts[1])
            timestamp_us = int(parts[2])
            raw1 = int(parts[3])
            mv1 = float(parts[4])
            raw2 = int(parts[5])
            mv2 = float(parts[6])
            skew = int(parts[7])
            misses = int(parts[8])
        except ValueError as exc:
            raise ProtocolError("Campo numérico inválido en trama D3", "numeric") from exc
        if min(seq, timestamp_us, raw1, raw2, skew, misses) < 0:
            raise ProtocolError("La trama D3 contiene un valor negativo", "range")
        if seq > UINT32_MAX or timestamp_us > UINT64_MAX or skew > UINT32_MAX or misses > UINT32_MAX:
            raise ProtocolError("Campo D3 excede el ancho entero del firmware", "range")
        if raw1 > ADC_MAX or raw2 > ADC_MAX:
            raise ProtocolError("Lectura raw fuera del rango ADC de 12 bits", "range")
        if not (math.isfinite(mv1) and math.isfinite(mv2)):
            raise ProtocolError("Lectura en mV no finita", "range")
        return Sample(seq, timestamp_us, raw1, mv1, raw2, mv2, skew, misses, "v3")

    if len(parts) == 3:
        try:
            timestamp_ms = int(parts[0])
            mv1, mv2 = float(parts[1]), float(parts[2])
        except ValueError as exc:
            raise ProtocolError("Formato legado debe ser t_ms,mV1,mV2", "legacy_numeric") from exc
        if timestamp_ms < 0 or not (math.isfinite(mv1) and math.isfinite(mv2)):
            raise ProtocolError("Valor inválido en trama legada", "legacy_range")
        return Sample(
            int(fallback_sequence), timestamp_ms * 1000, None, mv1, None, mv2, None, 0, "legacy-v1"
        )
    raise ProtocolError("Formato serial no reconocido", "unknown")


class QualityTracker:
    """Anota problemas de calidad sin descartar muestras válidas."""

    def __init__(self, timestamp_gap_us: int = TIMESTAMP_GAP_US) -> None:
        self.timestamp_gap_us = int(timestamp_gap_us)
        self.previous: Sample | None = None
        self.counts: Counter[str] = Counter()
        self.rail_windows = {"emg1": deque(maxlen=100), "emg2": deque(maxlen=100)}
        self.device_intervals_us: deque[float] = deque(maxlen=1000)
        self.rate_intervals_us: deque[float] = deque(maxlen=SAMPLE_RATE_WINDOW_INTERVALS)
        self.session_interval_count = 0
        self.session_interval_sum_us = 0.0
        self.session_interval_sq_us = 0.0
        self.sample_rate_status = "unvalidated"

    def update(self, sample: Sample) -> str:
        flags: list[str] = []
        self.counts["received_frames"] += 1
        if sample.protocol_version != "v3" or sample.emg1_raw is None or sample.emg2_raw is None:
            flags.append("legacy_raw_unavailable")
            self.counts["legacy_samples"] += 1
        is_duplicate = False
        is_restart = False
        sequence_step = 1
        if self.previous is not None and sample.protocol_version == "v3" and self.previous.protocol_version == "v3":
            previous_index = self.previous.sample_index
            sequence_step = (sample.sample_index - previous_index) & UINT32_MAX
            if sequence_step == 0:
                if sample.timestamp_us < self.previous.timestamp_us:
                    is_restart = True
                    flags.append("esp32_restart")
                    self.counts["esp32_restarts"] += 1
                    self.device_intervals_us.clear()
                    self.rate_intervals_us.clear()
                    self.sample_rate_status = "unvalidated"
                else:
                    is_duplicate = True
                    flags.append("duplicate_frame")
                    self.counts["duplicate_frames"] += 1
            elif sequence_step >= 0x80000000:
                is_restart = True
                flags.append("esp32_restart")
                self.counts["esp32_restarts"] += 1
                self.device_intervals_us.clear()
                self.rate_intervals_us.clear()
                self.sample_rate_status = "unvalidated"
            else:
                if sample.sample_index < previous_index:
                    flags.append("sequence_wrap")
                    self.counts["sequence_wraps"] += 1
                if sequence_step > 1:
                    missing = sequence_step - 1
                    flags.append("sequence_gap")
                    self.counts["sequence_gaps"] += 1
                    self.counts["missing_samples"] += missing
        if is_duplicate:
            return ";".join(flags)
        self.counts["samples"] += 1

        if sample.protocol_version == "v3" and sample.emg1_raw is not None and sample.emg2_raw is not None:
            for channel, value in (("emg1", sample.emg1_raw), ("emg2", sample.emg2_raw)):
                self.rail_windows[channel].append(value)
                if value <= QUALITY_RAIL_MARGIN or value >= ADC_MAX - QUALITY_RAIL_MARGIN:
                    flag = f"adc_near_rail_{channel}"
                    flags.append(flag)
                    self.counts["adc_rail_events"] += 1
                window = self.rail_windows[channel]
                if len(window) == window.maxlen and len(set(window)) == 1:
                    flags.append(f"flatline_{channel}")
                    self.counts["flatline_windows"] += 1

        if self.previous is not None and sample.protocol_version == "v3" and self.previous.protocol_version == "v3":
            if not is_restart:
                dt = sample.timestamp_us - self.previous.timestamp_us
                if dt > self.timestamp_gap_us:
                    flags.append("timestamp_gap")
                    self.counts["timestamp_gaps"] += 1
                elif dt <= 0:
                    flags.append("timestamp_non_monotonic")
                    self.counts["timestamp_non_monotonic"] += 1
                if dt > 0:
                    # Normalize a received interval by sequence advance. No missing row is synthesized.
                    interval = dt / sequence_step
                    self.device_intervals_us.append(interval)
                    self.rate_intervals_us.append(interval)
                    self.session_interval_count += 1
                    self.session_interval_sum_us += interval
                    self.session_interval_sq_us += interval * interval
                    if len(self.rate_intervals_us) < SAMPLE_RATE_MIN_INTERVALS:
                        self.sample_rate_status = "unvalidated"
                        flags.append("sample_rate_unvalidated")
                    else:
                        rolling_mean = sum(self.rate_intervals_us) / len(self.rate_intervals_us)
                        rate = 1_000_000.0 / rolling_mean
                        lower = TARGET_SAMPLE_RATE_HZ * (1.0 - SAMPLE_RATE_TOLERANCE)
                        upper = TARGET_SAMPLE_RATE_HZ * (1.0 + SAMPLE_RATE_TOLERANCE)
                        if not lower <= rate <= upper:
                            self.sample_rate_status = "outside_target_tolerance"
                            flags.append("sample_rate_out_of_range")
                            self.counts["sample_rate_out_of_range"] += 1
                        else:
                            self.sample_rate_status = "within_target_tolerance"
        if sample.deadline_misses:
            flags.append("firmware_deadline_miss")
            self.counts["firmware_deadline_miss_samples"] += 1
            self.counts["firmware_deadline_misses"] += sample.deadline_misses
        if not is_duplicate:
            self.previous = sample
        return ";".join(flags) if flags else "ok"

    def summary(self) -> dict[str, int]:
        return dict(self.counts)

    def metrics(self) -> dict[str, int | float | None]:
        intervals = list(self.device_intervals_us)
        nominal_interval = 1_000_000.0 / TARGET_SAMPLE_RATE_HZ
        mean_interval = sum(intervals) / len(intervals) if intervals else None
        jitter_rms = (
            math.sqrt(sum((value - nominal_interval) ** 2 for value in intervals) / len(intervals))
            if intervals else None
        )
        session_mean = (
            self.session_interval_sum_us / self.session_interval_count
            if self.session_interval_count else None
        )
        session_jitter = (
            math.sqrt(max(0.0, self.session_interval_sq_us / self.session_interval_count - nominal_interval**2))
            if self.session_interval_count else None
        )
        return {
            "device_interval_us": round(intervals[-1]) if intervals else None,
            "effective_sample_rate_hz": None if mean_interval is None else 1_000_000.0 / mean_interval,
            "device_jitter_rms_us": jitter_rms,
            "device_rate_scope": "rolling_last_1000_intervals",
            "sample_rate_status": self.sample_rate_status,
            "sample_rate_validation_intervals": len(self.rate_intervals_us),
            "effective_sample_rate_session_hz": None if session_mean is None else 1_000_000.0 / session_mean,
            "device_jitter_session_rms_us": session_jitter,
            "device_session_interval_count": self.session_interval_count,
        }


class HostTimingTracker:
    """Mide intervalos de llegada al host; no mide latencia unidireccional."""

    def __init__(self, window_size: int = 1000) -> None:
        self.intervals_ms: deque[float] = deque(maxlen=max(1, int(window_size)))
        self.previous_monotonic: float | None = None

    def update(self, received_monotonic: float) -> dict[str, float | None]:
        current = float(received_monotonic)
        interval: float | None = None
        if self.previous_monotonic is not None:
            delta = (current - self.previous_monotonic) * 1000.0
            if delta > 0 and math.isfinite(delta):
                interval = delta
                self.intervals_ms.append(delta)
        self.previous_monotonic = current
        if not self.intervals_ms:
            return {
                "host_interarrival_ms": interval,
                "host_effective_rate_hz": None,
                "host_jitter_rms_ms": None,
            }
        mean_interval = sum(self.intervals_ms) / len(self.intervals_ms)
        jitter_rms = math.sqrt(
            sum((value - mean_interval) ** 2 for value in self.intervals_ms) / len(self.intervals_ms)
        )
        return {
            "host_interarrival_ms": interval,
            "host_effective_rate_hz": 1000.0 / mean_interval,
            "host_jitter_rms_ms": jitter_rms,
        }


def make_protocol(
    repetitions: int = 8,
    seed: int | None = None,
    calibration_rest_s: float = 10.0,
    trial_rest_s: float = 4.0,
    movement_s: float = 3.0,
    final_rest_s: float = 2.0,
) -> list[Phase]:
    """Protocolo de adquisición: reposo inicial y siete clases activas."""
    if repetitions < 1:
        raise ValueError("repetitions debe ser al menos 1")
    durations = (calibration_rest_s, trial_rest_s, movement_s, final_rest_s)
    if any(not math.isfinite(float(value)) or float(value) < 0 for value in durations):
        raise ValueError("las duraciones deben ser finitas y no negativas")
    if float(movement_s) <= 0:
        raise ValueError("movement_s debe ser mayor que cero")
    phases = [Phase("reposo", "calibration_rest", 0, "CAL", float(calibration_rest_s))]
    trials = [movement for _ in range(repetitions) for movement in MOVEMENTS]
    random.Random(seed).shuffle(trials)
    repetitions_seen: Counter[str] = Counter()
    for index, movement in enumerate(trials, start=1):
        repetitions_seen[movement] += 1
        repetition = repetitions_seen[movement]
        trial_id = f"T{index:03d}"
        phases.append(Phase("reposo", "trial_rest", repetition, trial_id, float(trial_rest_s)))
        phases.append(Phase(movement, "movement", repetition, trial_id, float(movement_s)))
    phases.append(Phase("reposo", "final_rest", 0, "END", float(final_rest_s)))
    return phases


def phase_instruction(phase: Phase, phases: Iterable[Phase]) -> str:
    """Text cue; resting labels remain class 0 while cueing the upcoming gesture."""
    if phase.phase == "calibration_rest":
        return "Relaja brazo y mano para calibrar el reposo."
    if phase.phase == "trial_rest":
        next_movement = next(
            (item.movement for item in phases if item.trial_id == phase.trial_id and item.phase == "movement"),
            None,
        )
        return f"Prepárate para: {next_movement}." if next_movement else "Reposo previo al movimiento."
    if phase.phase == "movement":
        return f"Realiza ahora: {phase.movement}."
    if phase.phase == "final_rest":
        return "Reposo final."
    return phase.phase


@dataclass(frozen=True)
class ProtocolPosition:
    phase: Phase
    phase_elapsed_s: float
    elapsed_s: float
    total_duration_s: float
    remaining_s: float
    progress: float
    global_trial_index: int
    movements_completed: int
    total_movements: int


def protocol_position(phases: Iterable[Phase], elapsed_s: float) -> ProtocolPosition | None:
    """Devuelve fase activa, ensayo global y progreso a partir del reloj monotónico."""
    phase_list = list(phases)
    total = sum(max(0.0, float(phase.duration_s)) for phase in phase_list)
    elapsed = max(0.0, float(elapsed_s))
    if not math.isfinite(elapsed) or elapsed >= total:
        return None
    cursor = 0.0
    movements = [phase for phase in phase_list if phase.phase == "movement"]
    completed = 0
    for phase in phase_list:
        end = cursor + max(0.0, float(phase.duration_s))
        if phase.phase == "movement" and end <= elapsed:
            completed += 1
        if elapsed < end:
            trial_index = 0
            if str(phase.trial_id).startswith("T"):
                try:
                    trial_index = int(str(phase.trial_id)[1:])
                except ValueError:
                    trial_index = 0
            progress = 1.0 if total <= 0 else min(1.0, elapsed / total)
            return ProtocolPosition(
                phase=phase,
                phase_elapsed_s=max(0.0, elapsed - cursor),
                elapsed_s=elapsed,
                total_duration_s=total,
                remaining_s=max(0.0, total - elapsed),
                progress=progress,
                global_trial_index=trial_index,
                movements_completed=completed,
                total_movements=len(movements),
            )
        cursor = end
    return None


class SessionWriter:
    """Escribe una sesión exclusiva y retiene CSV parcial ante interrupciones."""

    def __init__(
        self,
        root: str | Path,
        participant_id: str,
        session_id: str,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        participant = self._safe_identifier(participant_id, "participant_id")
        session = self._safe_identifier(session_id, "session_id")
        participant_root = Path(root).expanduser() / participant
        participant_root.mkdir(parents=True, exist_ok=True)
        session_root = participant_root / session
        suffix = 1
        while True:
            candidate = session_root if suffix == 1 else participant_root / f"{session}_{suffix:02d}"
            try:
                candidate.mkdir(exist_ok=False)
                session_root = candidate
                break
            except FileExistsError:
                suffix += 1
        self.directory = session_root
        self.partial_path = self.directory / "recording.partial.csv"
        self.final_path = self.directory / "recording.csv"
        self.metadata_path = self.directory / "metadata.json"
        self.participant_id = participant
        self.session_id = session
        self.metadata: dict[str, Any] = dict(metadata or {})
        self.metadata.update(
            {
                "participant_id": participant,
                "session_id": session,
                "created_utc": datetime.now(timezone.utc).isoformat(),
                "status": "recording",
                "completed": False,
                "csv_file": self.partial_path.name,
            }
        )
        self._write_metadata()
        self._file = self.partial_path.open("x", newline="", encoding="utf-8-sig")
        self._writer = csv.DictWriter(self._file, fieldnames=CSV_FIELDS, extrasaction="ignore")
        self._writer.writeheader()
        self._file.flush()
        self._rows = 0
        self._finished = False

    @staticmethod
    def _safe_identifier(value: str, name: str) -> str:
        text = str(value).strip()
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,31}", text):
            raise ValueError(f"{name} debe ser un identificador seudónimo alfanumérico de 1 a 32 caracteres")
        return text

    def _write_metadata(self) -> None:
        temporary = self.metadata_path.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(self.metadata, indent=2, ensure_ascii=False), encoding="utf-8")
        temporary.replace(self.metadata_path)

    def write(
        self,
        sample: Sample,
        phase: Phase,
        quality: str,
        processed: ProcessedSample | None = None,
        elapsed_s: float | None = None,
        phase_elapsed_s: float | None = None,
        timing: dict[str, Any] | None = None,
    ) -> None:
        if self._finished:
            raise RuntimeError("La sesión ya está finalizada")
        processed = processed or ProcessedSample(None, None, None, None, "sin_calibrar", "sin_calibrar", "sin_calibrar", "not_processed", 0.0)
        timing = timing or {}
        trial_text = str(phase.trial_id)
        try:
            global_trial_index = int(trial_text[1:]) if trial_text.startswith("T") else 0
        except ValueError:
            global_trial_index = 0

        def optional_number(name: str, digits: int = 6) -> str:
            value = timing.get(name)
            if value is None:
                return ""
            numeric = float(value)
            return "" if not math.isfinite(numeric) else f"{numeric:.{digits}f}"

        self._writer.writerow(
            {
                "participant_id": self.participant_id,
                "session_id": self.session_id,
                "trial_id": phase.trial_id,
                "sample_index": sample.sample_index,
                "timestamp_us": sample.timestamp_us,
                "time_from_start_s": "" if elapsed_s is None else f"{float(elapsed_s):.6f}",
                "phase_elapsed_s": "" if phase_elapsed_s is None else f"{float(phase_elapsed_s):.6f}",
                "global_trial_index": global_trial_index,
                "class_id": CLASS_IDS.get(phase.movement, 0),
                "emg1_raw": sample.emg1_raw,
                "emg1_mV": f"{sample.emg1_mV:.3f}",
                "emg2_raw": sample.emg2_raw,
                "emg2_mV": f"{sample.emg2_mV:.3f}",
                "channel_skew_us": sample.channel_skew_us,
                "firmware_deadline_misses": sample.deadline_misses,
                "protocol_version": sample.protocol_version,
                "movement": phase.movement,
                "phase": phase.phase,
                "repetition": phase.repetition,
                "phase_duration_s": phase.duration_s,
                "emg1_filtered_mV": "" if processed.emg1_filtered_mV is None else f"{processed.emg1_filtered_mV:.6f}",
                "emg2_filtered_mV": "" if processed.emg2_filtered_mV is None else f"{processed.emg2_filtered_mV:.6f}",
                "emg1_rms_mV": "" if processed.emg1_rms_mV is None else f"{processed.emg1_rms_mV:.6f}",
                "emg2_rms_mV": "" if processed.emg2_rms_mV is None else f"{processed.emg2_rms_mV:.6f}",
                "activation_flexors": processed.activation_flexors,
                "activation_extensors": processed.activation_extensors,
                "activation_state": processed.activation_state,
                "processing_quality": processed.processing_quality,
                "processing_time_ms": f"{processed.processing_time_ms:.6f}",
                "movement_label_source": "protocol",
                "model_prediction": "",
                "data_integrity": "valid" if quality == "ok" else "warning",
                "device_interval_us": optional_number("device_interval_us", 0),
                "device_jitter_us": optional_number("device_jitter_rms_us", 6),
                "effective_sample_rate_hz": optional_number("effective_sample_rate_hz", 6),
                "host_interarrival_ms": optional_number("host_interarrival_ms", 6),
                "host_jitter_rms_ms": optional_number("host_jitter_rms_ms", 6),
                "signal_quality": quality,
            }
        )
        self._rows += 1
        if self._rows % 250 == 0:
            self._file.flush()

    def finish(self, completed: bool = True, summary: dict[str, Any] | None = None) -> dict[str, str]:
        if self._finished:
            path = self.final_path if completed else self.partial_path
            return {"csv_path": str(path), "metadata_path": str(self.metadata_path)}
        self._file.flush()
        self._file.close()
        if completed:
            self.partial_path.replace(self.final_path)
            csv_path = self.final_path
            status = "completed"
            csv_name = self.final_path.name
        else:
            csv_path = self.partial_path
            status = "incomplete"
            csv_name = self.partial_path.name
        self.metadata.update(
            {
                "status": status,
                "completed": bool(completed),
                "finished_utc": datetime.now(timezone.utc).isoformat(),
                "samples_recorded": self._rows,
                "csv_file": csv_name,
                "summary": summary or {},
            }
        )
        self._write_metadata()
        self._finished = True
        return {"csv_path": str(csv_path), "metadata_path": str(self.metadata_path)}


def record_serial_frame(
    writer: SessionWriter,
    tracker: QualityTracker,
    line: str | bytes,
    phase: Phase,
    fallback_sequence: int = 0,
    extra_quality_flags: Iterable[str] = (),
    signal_processor: SignalProcessor | None = None,
    elapsed_s: float | None = None,
    phase_elapsed_s: float | None = None,
    timing: dict[str, Any] | None = None,
) -> tuple[Sample, str]:
    """Decodifica, puntúa y escribe una trama válida, manteniendo sus etiquetas."""
    sample = parse_serial_line(line, fallback_sequence=fallback_sequence)
    if sample.protocol_version != "v3" or sample.emg1_raw is None or sample.emg2_raw is None:
        raise ProtocolError("El CSV de adquisición requiere una trama D3 con ADC raw", "legacy_not_recordable")
    flags = tracker.update(sample)
    if "duplicate_frame" in flags.split(";"):
        raise ProtocolError("Trama D3 duplicada; no avanza DSP ni se guarda", "duplicate_frame")
    if tracker.metrics()["sample_rate_status"] == "unvalidated" and "sample_rate_out_of_range" not in flags.split(";"):
        flags = ";".join(([flags] if flags != "ok" else []) + ["sample_rate_unvalidated"])
    additional = tuple(flag for flag in extra_quality_flags if flag and flag != "ok")
    if additional:
        flags = ";".join(([flags] if flags != "ok" else []) + list(additional))
    processed = signal_processor.process(sample, phase, quality_flags=flags) if signal_processor is not None else None
    writer.write(
        sample,
        phase,
        flags,
        processed=processed,
        elapsed_s=elapsed_s,
        phase_elapsed_s=phase_elapsed_s,
        timing=timing,
    )
    return sample, flags


def phase_at_elapsed(phases: Iterable[Phase], elapsed_s: float) -> Phase | None:
    elapsed = max(0.0, float(elapsed_s))
    for phase in phases:
        if elapsed < phase.duration_s:
            return phase
        elapsed -= phase.duration_s
    return None


@dataclass(frozen=True)
class ReaderPacket:
    received_monotonic: float
    line: str


@dataclass(frozen=True)
class ReaderFailure:
    message: str


class SerialReader(threading.Thread):
    """Lee líneas desde un objeto pyserial; no interpreta ni modifica la señal."""

    def __init__(self, serial_port: Any, output_queue: queue.Queue[Any]) -> None:
        super().__init__(name="emg-serial-reader", daemon=True)
        self.serial_port = serial_port
        self.output_queue = output_queue
        self.stop_event = threading.Event()
        self.dropped_lines = 0
        self.failure_message: str | None = None

    def run(self) -> None:
        while not self.stop_event.is_set():
            try:
                raw = self.serial_port.readline()
            except Exception as exc:  # pyserial errors vary by OS and driver
                self.failure_message = str(exc)
                try:
                    self.output_queue.put_nowait(ReaderFailure(self.failure_message))
                except queue.Full:
                    pass
                return
            if not raw:
                continue
            try:
                line = raw.decode("ascii").strip() if isinstance(raw, bytes) else str(raw).strip()
            except UnicodeDecodeError:
                line = "\ufffd"
            packet = ReaderPacket(time.monotonic(), line)
            try:
                self.output_queue.put_nowait(packet)
            except queue.Full:
                self.dropped_lines += 1


class PortSelectionError(RuntimeError):
    """Puerto no disponible o selección interactiva inválida."""


@dataclass(frozen=True)
class LaunchDetails:
    port: str
    participant_id: str


def create_dashboard_figure(plt: Any = None) -> tuple[Any, tuple[Any, ...], dict[str, Any]]:
    """Crea el tablero de cuatro paneles sin abrir un puerto serial."""
    if plt is None:
        import matplotlib.pyplot as plt

    figure, grid = plt.subplots(2, 2, figsize=(12, 8), sharex=True)
    axes = tuple(grid.flat)
    panel_setup = (
        ("Flexores: cruda y filtrada", "mV — flexores GPIO34"),
        ("Flexores: RMS", "RMS (mV)"),
        ("Extensores: cruda y filtrada", "mV — extensores GPIO35"),
        ("Extensores: RMS", "RMS (mV)"),
    )
    for axis, (title, ylabel) in zip(axes, panel_setup):
        axis.set_title(title)
        axis.set_ylabel(ylabel)
        axis.set_xlabel("Tiempo relativo (s), ventana móvil de 5 s")
        axis.set_xlim(-PLOT_WINDOW_SECONDS, 0.05)
        axis.grid(True, alpha=0.3)

    lines: dict[str, Any] = {}
    for axis_index, prefix in ((0, "emg1"), (2, "emg2")):
        channel_name = "Flexor" if prefix == "emg1" else "Extensor"
        lines[f"{prefix}_raw"], = axes[axis_index].plot([], [], label=f"{channel_name} cruda")
        lines[f"{prefix}_filtered"], = axes[axis_index].plot([], [], label=f"{channel_name} filtrada")
        axes[axis_index].legend(loc="upper right")
    lines["emg1_rms"], = axes[1].plot([], [], label="RMS flexores")
    lines["emg2_rms"], = axes[3].plot([], [], label="RMS extensores")
    axes[1].legend(loc="upper right")
    axes[3].legend(loc="upper right")
    figure.suptitle("Adquisición EMG dual — previsualización no guardada")
    return figure, axes, lines


def _port_text(port: Any) -> tuple[str, str, str]:
    return (
        str(getattr(port, "device", "")),
        str(getattr(port, "description", "")),
        str(getattr(port, "hwid", "")),
    )


def select_serial_port(
    ports: Iterable[Any],
    input_fn: Any = input,
    output_fn: Any = print,
) -> str:
    """Selecciona cualquier adaptador serial disponible, sin fijar el puerto del equipo."""
    available = list(ports)
    if not available:
        raise PortSelectionError("No hay puertos seriales disponibles. Conecta la placa y vuelve a ejecutar; usa --list-ports para revisar los adaptadores detectados.")
    markers = ("cp210", "silicon labs", "ch340", "ch910", "ftdi", "esp32", "usb serial", "usb-serial", "usbserial", "usbmodem", "ttyusb", "ttyacm")
    recognized = [
        port for port in available
        if any(marker in " ".join(_port_text(port)).lower() for marker in markers)
    ]
    candidates = recognized or available
    if len(candidates) == 1:
        device = _port_text(candidates[0])[0]
        if device:
            return device
        raise PortSelectionError("El adaptador serial detectado no tiene un nombre de dispositivo válido.")
    output_fn("Hay varios puertos seriales; elige el que corresponda a la placa:")
    for index, port in enumerate(candidates, start=1):
        device, description, hwid = _port_text(port)
        output_fn(f"  {index}. {device}: {description} [{hwid}]")
    choice = str(input_fn("Número o nombre del puerto: ")).strip()
    for index, port in enumerate(candidates, start=1):
        device = _port_text(port)[0]
        if device and (choice == str(index) or choice.casefold() == device.casefold()):
            return device
    raise PortSelectionError(f"Selección de puerto inválida: {choice!r}")

def resolve_launch_details(
    args: argparse.Namespace,
    ports: Iterable[Any] | None = None,
    input_fn: Any = input,
    output_fn: Any = print,
) -> LaunchDetails:
    """Completa por consola los datos omitidos en la ejecución directa del archivo."""
    port = args.port
    if not port:
        if ports is None:
            try:
                from serial.tools import list_ports
            except ImportError as exc:
                raise PortSelectionError("pyserial no está disponible en el intérprete seleccionado.") from exc
            ports = list_ports.comports()
        port = select_serial_port(ports, input_fn=input_fn, output_fn=output_fn)
    participant_id = args.participant_id
    while not participant_id:
        participant_id = str(input_fn("ID seudónimo de participante (ejemplo SUBJECT_001): ")).strip()
        try:
            SessionWriter._safe_identifier(participant_id, "participant_id")
        except ValueError as exc:
            output_fn(f"ID no válido: {exc}")
            participant_id = ""
    try:
        SessionWriter._safe_identifier(participant_id, "participant_id")
    except ValueError as exc:
        raise ValueError(f"ID seudónimo inválido: {exc}") from exc
    return LaunchDetails(str(port), str(participant_id))


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=f"OWO Modo 1 {MODE1_APP_VERSION}")
    parser.add_argument("--port", help="Puerto serial de la placa; si se omite, detecta o solicita elegir entre adaptadores disponibles")
    parser.add_argument("--baud", type=int, default=DEFAULT_BAUD)
    parser.add_argument("--participant-id", help="ID seudónimo, por ejemplo SUBJECT_001; no usar nombre personal")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Raíz local de exportación CSV/JSON")
    parser.add_argument("--list-ports", action="store_true", help="Lista puertos detectados y termina sin abrirlos")
    parser.add_argument("--repetitions", type=int, default=8, help="Repeticiones por cada clase activa (predeterminado: 8)")
    parser.add_argument("--calibration-rest", dest="calibration_rest_s", type=float, default=10.0, help="Duración del reposo inicial en segundos")
    parser.add_argument("--trial-rest", dest="trial_rest_s", type=float, default=4.0, help="Reposo antes de cada movimiento, en segundos")
    parser.add_argument("--movement-duration", dest="movement_s", type=float, default=3.0, help="Duración de cada movimiento, en segundos")
    parser.add_argument("--final-rest", dest="final_rest_s", type=float, default=2.0, help="Reposo final en segundos")
    parser.add_argument("--seed", type=int, help="Semilla reproducible para aleatorizar el orden de ensayos")
    return parser


class RecorderGUI:
    """Interfaz de adquisición, etiquetado temporal y exportación CSV/JSON."""

    def __init__(
        self, serial_port: Any, port_name: str, participant_id: str,
        output_root: str | Path = DEFAULT_OUTPUT, baud: int = DEFAULT_BAUD,
        repetitions: int = 8, calibration_rest_s: float = 10.0,
        trial_rest_s: float = 4.0, movement_s: float = 3.0,
        final_rest_s: float = 2.0, seed: int | None = None,
    ) -> None:
        self.serial_port, self.port_name = serial_port, port_name
        self.participant_id, self.output_root = participant_id, Path(output_root)
        self.baud = int(baud)
        self.protocol_options = {
            "repetitions": int(repetitions), "calibration_rest_s": float(calibration_rest_s),
            "trial_rest_s": float(trial_rest_s), "movement_s": float(movement_s),
            "final_rest_s": float(final_rest_s),
        }
        self.requested_seed = seed
        self.incoming: queue.Queue[Any] = queue.Queue(maxsize=20000)
        self.reader = SerialReader(serial_port, self.incoming)
        self.tracker, self.host_timing = QualityTracker(), HostTimingTracker()
        self.signal_processor = SignalProcessor()
        self.active_writer: SessionWriter | None = None
        self.active_phases: list[Phase] = []
        self.record_started: float | None = None
        self.seed: int | None = None
        self.last_sample: Sample | None = None
        self.last_processed: ProcessedSample | None = None
        self.last_valid_at: float | None = None
        self.last_v3_at: float | None = None
        self.bad_frames = 0
        self.invalid_frame_counts: Counter[str] = Counter()
        self._reported_queue_drops = 0
        self._session_queue_drops_at_start = 0
        self._session_integrity_reasons: list[str] = []
        self._session_first_elapsed_s: float | None = None
        self._session_last_elapsed_s: float | None = None
        self._movement_rows: Counter[str] = Counter()
        self.prestart_packets_rejected = 0
        self._last_session_outcome = ""
        self._preview_quality = "sin señal"
        self.reader_failure: str | None = None
        self.series_names = ("emg1_raw", "emg1_filtered", "emg1_rms", "emg2_raw", "emg2_filtered", "emg2_rms")
        self.curves = {name: deque(maxlen=PLOT_MAX_SAMPLES) for name in self.series_names}
        self.times: deque[float] = deque(maxlen=PLOT_MAX_SAMPLES)
        self.figure: Any = None
        self.axes: tuple[Any, ...] = ()
        self.lines: dict[str, Any] = {}
        self.status: Any = None
        self.protocol_text: Any = None
        self.progress_line: Any = None
        self.start_button: Any = None
        self.stop_button: Any = None

    def run(self) -> None:
        """Abre la GUI y garantiza cierre del lector y del puerto ante fallos."""
        try:
            self._run_window()
        finally:
            self.close()

    def _run_window(self) -> None:
        import matplotlib.pyplot as plt
        from matplotlib.animation import FuncAnimation
        from matplotlib.widgets import Button

        self.figure, self.axes, self.lines = create_dashboard_figure(plt)
        self.figure.subplots_adjust(left=0.09, right=0.98, top=0.90, bottom=0.36, hspace=0.48, wspace=0.32)
        self.protocol_text = self.figure.text(
            0.08, 0.32, "Esperando una trama D3 válida; la vista previa no se guarda.", fontsize=8, wrap=True
        )
        self.status = self.figure.text(0.08, 0.235, self._status_text(), fontsize=8, wrap=True)
        progress_axis = self.figure.add_axes([0.08, 0.14, 0.46, 0.03])
        progress_axis.set(xlim=(0, 1), ylim=(0, 1))
        progress_axis.set_xticks([])
        progress_axis.set_yticks([])
        progress_axis.set_title("Progreso del protocolo", fontsize=8, loc="left")
        progress_axis.set_facecolor("#e8e8e8")
        self.progress_line, = progress_axis.plot([0, 0], [0.5, 0.5], color="#238636", linewidth=8, solid_capstyle="butt")
        self.start_button = Button(self.figure.add_axes([0.64, 0.045, 0.14, 0.06]), "Iniciar grabación")
        self.stop_button = Button(self.figure.add_axes([0.81, 0.045, 0.14, 0.06]), "Detener y guardar")
        self.start_button.on_clicked(self.start_recording)
        self.stop_button.on_clicked(lambda _event: self.stop_recording(False, "user_stop"))
        self.figure.canvas.mpl_connect("close_event", self.close)
        self.reader.start()
        self.animation = FuncAnimation(self.figure, self._refresh, interval=50, blit=False, cache_frame_data=False)
        plt.show()

    def start_recording(self, _event: Any = None) -> None:
        if self.active_writer is not None:
            return
        now = time.monotonic()
        if self.last_v3_at is None or now - self.last_v3_at > SERIAL_TIMEOUT_S:
            if self.status is not None:
                self.status.set_text("No inicia: espera una trama D3 válida reciente para conservar ADC raw.")
                self.figure.canvas.draw_idle()
            return
        while True:
            try:
                self.incoming.get_nowait()
            except queue.Empty:
                break
        reset_input = getattr(self.serial_port, "reset_input_buffer", None)
        if reset_input is not None:
            try:
                reset_input()
            except Exception:
                pass
        self.tracker, self.host_timing = QualityTracker(), HostTimingTracker()
        self.bad_frames, self.invalid_frame_counts = 0, Counter()
        self._reported_queue_drops = self.reader.dropped_lines
        self.seed = self.requested_seed if self.requested_seed is not None else random.SystemRandom().randint(0, 2**31 - 1)
        self.active_phases = make_protocol(seed=self.seed, **self.protocol_options)
        calibration_expected = int(round(self.protocol_options["calibration_rest_s"] * TARGET_SAMPLE_RATE_HZ))
        calibration_samples = max(
            1,
            calibration_expected - 2 * FILTER_WARMUP_SAMPLES - 50,
        )
        self.signal_processor = SignalProcessor(
            calibration_samples=calibration_samples,
            calibration_phase_expected_samples=calibration_expected,
        )
        self._session_queue_drops_at_start = self.reader.dropped_lines
        self._reported_queue_drops = self.reader.dropped_lines
        self._session_integrity_reasons = []
        self._session_first_elapsed_s = None
        self._session_last_elapsed_s = None
        self._movement_rows = Counter()
        self.prestart_packets_rejected = 0
        self.reader_failure = None
        self._last_session_outcome = ""
        session_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "_" + uuid.uuid4().hex[:6]
        metadata = {
            "application": "grabador_emg_v3", "application_version": MODE1_APP_VERSION,
            "protocol_version": "v3-with-legacy-reader",
            "firmware_expected": "emg_grabar_v3.ino (D3); sketch cargado no confirmado por serial",
            "firmware_confirmed_on_device": False, "board": "ESP32S Dev Module / ESP32-D0WD-V3",
            "python_executable": sys.executable, "python_version": sys.version,
            "dependency_versions": installed_dependency_versions(),
            "serial_port": self.port_name, "baud": self.baud, "serial_timeout_s": SERIAL_TIMEOUT_S,
            "target_sample_rate_hz": TARGET_SAMPLE_RATE_HZ, "adc_resolution_bits": 12,
            "analog_inputs": {"emg1_flexor": 34, "emg2_extensor": 35},
            "lead_off_detection": "not available until wiring is physically checked",
            "lead_off_pin_plan": {"sensor1_lo_plus": 32, "sensor1_lo_minus": 33, "sensor2_lo_plus": 25, "sensor2_lo_minus": 27, "physical_wiring_confirmed": False},
            "servo_control": "none: acquisition application does not command servos",
            "raw_signal_policy": "ADC raw and mV are separate from causal filtered values; no interpolation",
            "millivolt_method": "ESP32 analogReadMilliVolts calibrated conversion, acquired separately from raw reading",
            "signal_processing": self.signal_processor.filter_config(),
            "protocol_settings": self.protocol_options, "trial_order_seed": self.seed,
            "trial_plan": [asdict(item) for item in self.active_phases],
            "movement_label_source": "protocol",
            "model_prediction": "not computed in Mode 1; CSV column remains empty",
            "host_timing_semantics": "receive interval and Python processing time; not one-way or end-to-end latency",
        }
        self.active_writer = SessionWriter(self.output_root, self.participant_id, session_id, metadata)
        self.record_started = time.monotonic()
        if self.start_button is not None:
            self.start_button.label.set_text("Grabando")
        if self.status is not None:
            self.status.set_text(f"Grabando en {self.active_writer.directory}")
            self.figure.canvas.draw_idle()

    def _mark_integrity_issue(self, reason: str) -> None:
        if reason and reason not in self._session_integrity_reasons:
            self._session_integrity_reasons.append(reason)

    def _process_packet(self, packet: ReaderPacket | ReaderFailure) -> None:
        if isinstance(packet, ReaderFailure):
            self.reader_failure = packet.message
            if self.active_writer is not None:
                self._mark_integrity_issue("serial_error")
            return
        if not isinstance(packet, ReaderPacket) or not packet.line or packet.line.startswith("#"):
            return
        active = self.active_writer is not None and self.record_started is not None
        if active and packet.received_monotonic < self.record_started:
            self.prestart_packets_rejected += 1
            return
        try:
            sample = parse_serial_line(packet.line, fallback_sequence=self.tracker.counts["samples"])
        except ProtocolError as exc:
            self.bad_frames += 1
            self.invalid_frame_counts[exc.code] += 1
            if active:
                self._mark_integrity_issue(f"frame_error:{exc.code}")
            return

        if active and (sample.protocol_version != "v3" or sample.emg1_raw is None or sample.emg2_raw is None):
            self.invalid_frame_counts["legacy_not_recordable"] += 1
            self._mark_integrity_issue("legacy_frame_during_acquisition")
            return

        elapsed: float | None = None
        phase_elapsed: float | None = None
        phase: Phase | None = None
        if active:
            assert self.record_started is not None
            elapsed = packet.received_monotonic - self.record_started
            position = protocol_position(self.active_phases, elapsed)
            if position is None:
                return
            phase, phase_elapsed = position.phase, position.phase_elapsed_s

        quality = self.tracker.update(sample)
        quality_tokens = set(quality.split(";"))
        if "duplicate_frame" in quality_tokens:
            self.invalid_frame_counts["duplicate_frame"] += 1
            if active:
                self._mark_integrity_issue("duplicate_frame")
            return
        if sample.protocol_version == "v3" and self.tracker.metrics()["sample_rate_status"] == "unvalidated":
            if "sample_rate_unvalidated" not in quality_tokens:
                quality = ";".join(([quality] if quality != "ok" else []) + ["sample_rate_unvalidated"])

        if self.reader.dropped_lines > self._reported_queue_drops:
            quality = ";".join(([quality] if quality != "ok" else []) + ["host_queue_drop"])
            self._reported_queue_drops = self.reader.dropped_lines
            if active:
                self._mark_integrity_issue("host_queue_drop")
        quality_tokens = set(quality.split(";"))
        for flag in (
            "sequence_gap", "sequence_non_monotonic", "esp32_restart", "timestamp_gap",
            "timestamp_non_monotonic", "host_queue_drop", "sample_rate_out_of_range",
            "firmware_deadline_miss", "adc_near_rail_emg1", "adc_near_rail_emg2",
            "flatline_emg1", "flatline_emg2",
        ):
            if active and flag in quality_tokens:
                self._mark_integrity_issue(flag)

        processed = self.signal_processor.process(sample, phase, quality_flags=quality)
        self.last_processed = processed
        host = self.host_timing.update(packet.received_monotonic)
        if active and phase is not None and elapsed is not None:
            self.active_writer.write(
                sample, phase, quality, processed=processed, elapsed_s=elapsed,
                phase_elapsed_s=phase_elapsed,
                timing={
                    **self.tracker.metrics(),
                    "host_interarrival_ms": host["host_interarrival_ms"],
                    "host_jitter_rms_ms": host["host_jitter_rms_ms"],
                },
            )
            if self._session_first_elapsed_s is None:
                self._session_first_elapsed_s = elapsed
            self._session_last_elapsed_s = elapsed
            if phase.phase == "movement":
                self._movement_rows[str(phase.trial_id)] += 1
        self.last_sample, self.last_valid_at = sample, packet.received_monotonic
        if sample.protocol_version == "v3":
            self.last_v3_at = packet.received_monotonic
        self._preview_quality = processed.processing_quality
        self._append_plot_sample(packet.received_monotonic, sample, processed)

    def _drain_queued_packets(self, cutoff_monotonic: float) -> None:
        queued: list[Any] = []
        while True:
            try:
                queued.append(self.incoming.get_nowait())
            except queue.Empty:
                break
        for packet in queued:
            if isinstance(packet, ReaderFailure):
                self._process_packet(packet)
            elif isinstance(packet, ReaderPacket) and packet.received_monotonic <= cutoff_monotonic:
                self._process_packet(packet)

    def _completion_metrics(self, elapsed: float, duration: float) -> dict[str, Any]:
        planned_samples = int(round(duration * TARGET_SAMPLE_RATE_HZ))
        rows = self.active_writer._rows if self.active_writer is not None else 0
        coverage = rows / planned_samples if planned_samples else 0.0
        if self._session_first_elapsed_s is not None and self._session_last_elapsed_s is not None:
            observed_span = max(0.0, self._session_last_elapsed_s - self._session_first_elapsed_s)
        else:
            observed_span = 0.0
        duration_coverage = observed_span / duration if duration > 0 else 0.0
        movement_phases = [phase for phase in self.active_phases if phase.phase == "movement"]
        completed_movements = 0
        for phase in movement_phases:
            expected = int(round(phase.duration_s * TARGET_SAMPLE_RATE_HZ))
            if expected and self._movement_rows[str(phase.trial_id)] >= int(round(expected * COMPLETION_MIN_COVERAGE)):
                completed_movements += 1
        dropped_session = max(0, self.reader.dropped_lines - self._session_queue_drops_at_start)
        communication = {
            "serial_read_errors": int(self.reader.failure_message is not None),
            "host_queue_dropped_lines": dropped_session,
            "bad_serial_frames": self.bad_frames,
            "duplicate_frames": self.invalid_frame_counts.get("duplicate_frame", 0),
            "missing_device_samples": self.tracker.counts.get("missing_samples", 0),
            "timestamp_gaps": self.tracker.counts.get("timestamp_gaps", 0),
            "device_restarts": self.tracker.counts.get("esp32_restarts", 0),
            "sample_rate_out_of_range_events": self.tracker.counts.get("sample_rate_out_of_range", 0),
        }
        return {
            **self.tracker.summary(), "device_metrics": self.tracker.metrics(),
            "calibration": self.signal_processor.calibration_metadata(),
            "bad_serial_frames": self.bad_frames, "invalid_frame_counts": dict(self.invalid_frame_counts),
            "crc_errors": self.invalid_frame_counts.get("crc", 0),
            "host_queue_dropped_lines": dropped_session,
            "expected_sample_pairs_by_elapsed_time": int(round(min(elapsed, duration) * TARGET_SAMPLE_RATE_HZ)),
            "planned_sample_pairs": planned_samples,
            "samples_recorded": rows,
            "sample_coverage_fraction": coverage,
            "observed_time_coverage_fraction": duration_coverage,
            "first_sample_elapsed_s": self._session_first_elapsed_s,
            "last_sample_elapsed_s": self._session_last_elapsed_s,
            "valid_serial_frames_received": self.tracker.counts.get("samples", 0),
            "sequence_missing_samples": self.tracker.counts.get("missing_samples", 0),
            "prestart_packets_rejected": self.prestart_packets_rejected,
            "planned_movement_count": len(movement_phases),
            "completed_movement_count": completed_movements,
            "movement_rows_by_trial": dict(self._movement_rows),
            "communication_interruptions": communication,
            "integrity_issues": list(self._session_integrity_reasons),
            "device_rate_scope": "rolling_last_1000_intervals; session rate separately in device_metrics",
            "stop_reason": getattr(self, "_pending_stop_reason", "unknown"),
            "elapsed_s": elapsed, "protocol_duration_s": duration,
        }

    def stop_recording(self, completed: bool, reason: str, cutoff_monotonic: float | None = None) -> None:
        if self.active_writer is None:
            return
        cutoff = time.monotonic() if cutoff_monotonic is None else float(cutoff_monotonic)
        self._pending_stop_reason = reason
        self._drain_queued_packets(cutoff)
        if self.reader.failure_message is not None:
            self.reader_failure = self.reader.failure_message
            self._mark_integrity_issue("serial_error")
        elapsed = 0.0 if self.record_started is None else max(0.0, cutoff - self.record_started)
        duration = sum(phase.duration_s for phase in self.active_phases)
        summary = self._completion_metrics(elapsed, duration)
        requested_complete = bool(completed)
        data_complete = (
            requested_complete
            and reason == "protocol_complete"
            and elapsed + COMPLETION_TIME_TOLERANCE_S >= duration
            and summary["sample_coverage_fraction"] >= COMPLETION_MIN_COVERAGE
            and summary["observed_time_coverage_fraction"] >= COMPLETION_MIN_COVERAGE
            and summary["completed_movement_count"] == summary["planned_movement_count"]
            and summary["calibration"]["complete"]
            and not self._session_integrity_reasons
            and summary["host_queue_dropped_lines"] == 0
            and self.reader.failure_message is None
            and not any(self.invalid_frame_counts.values())
            and self.tracker.metrics()["sample_rate_status"] == "within_target_tolerance"
        )
        if requested_complete and not data_complete:
            reason = "data_integrity_failure"
            summary["integrity_issues"] = list(self._session_integrity_reasons)
            if not summary["integrity_issues"]:
                if not summary["calibration"]["complete"]:
                    summary["integrity_issues"].append("calibration_incomplete")
                else:
                    summary["integrity_issues"].append("coverage_or_protocol_incomplete")
        summary["stop_reason"] = reason
        summary["completion_requested"] = requested_complete
        summary["completed"] = data_complete
        output = self.active_writer.finish(completed=data_complete, summary=summary)
        self.active_writer = None
        self.record_started = None
        self._last_session_outcome = f"{'Completa' if data_complete else 'Parcial'}: {output['csv_path']}"
        if self.start_button is not None:
            self.start_button.label.set_text("Iniciar grabación")
        if self.status is not None:
            self.status.set_text(self._last_session_outcome)
            self.figure.canvas.draw_idle()

    def _append_plot_sample(self, received_monotonic: float, sample: Sample, processed: ProcessedSample) -> None:
        self.times.append(received_monotonic)
        row = {
            "emg1_raw": sample.emg1_mV, "emg1_filtered": processed.emg1_filtered_mV,
            "emg1_rms": processed.emg1_rms_mV, "emg2_raw": sample.emg2_mV,
            "emg2_filtered": processed.emg2_filtered_mV, "emg2_rms": processed.emg2_rms_mV,
        }
        for key, value in row.items():
            self.curves[key].append(float("nan") if value is None else float(value))
        while self.times and self.times[0] < received_monotonic - PLOT_WINDOW_SECONDS:
            self.times.popleft()
            for values in self.curves.values():
                values.popleft()

    def _status_text(self) -> str:
        metrics, counts = self.tracker.metrics(), self.tracker.summary()
        rate = metrics["effective_sample_rate_hz"]
        channels = self.signal_processor.calibration_metadata()["channels"]
        flexor_activation = channels["emg1_flexor"]["activation_threshold_mV"]
        extensor_activation = channels["emg2_extensor"]["activation_threshold_mV"]
        flexor_release = channels["emg1_flexor"]["release_threshold_mV"]
        extensor_release = channels["emg2_extensor"]["release_threshold_mV"]
        fmt = lambda value: "n/d" if value is None else f"{value:.3f}"
        thresholds = (
            f"umbrales F activación/liberación {fmt(flexor_activation)}/{fmt(flexor_release)} mV; "
            f"E {fmt(extensor_activation)}/{fmt(extensor_release)} mV"
        )
        warnings_now = []
        if self.bad_frames:
            warnings_now.append(f"rechazadas {self.bad_frames} (CRC {self.invalid_frame_counts.get('crc', 0)})")
        dropped = max(0, self.reader.dropped_lines - self._session_queue_drops_at_start) if self.active_writer else self.reader.dropped_lines
        if dropped:
            warnings_now.append(f"cola perdió {dropped}")
        if counts.get("missing_samples"):
            warnings_now.append(f"secuencia perdió {counts['missing_samples']}")
        activation = self.last_processed.activation_state if self.last_processed else "sin señal"
        connected = self.reader_failure is None and self.last_v3_at is not None and time.monotonic() - self.last_v3_at <= SERIAL_TIMEOUT_S
        connection = "D3 conectado" if connected else "sin D3 reciente"
        progress = "progreso sin sesión"
        if self.active_writer is not None and self.record_started is not None:
            position = protocol_position(self.active_phases, max(0.0, time.monotonic() - self.record_started))
            if position is None:
                progress = "progreso 100%"
            else:
                progress = (
                    f"progreso {position.movements_completed}/{position.total_movements} movimientos, "
                    f"{position.progress * 100:.1f}%"
                )
        elif self._last_session_outcome:
            progress = self._last_session_outcome
        quality = self._preview_quality or "sin señal"
        return (
            f"Paciente {self.participant_id} | {self.port_name} @ {self.baud} | {connection} | {progress}\n"
            f"válidas {counts.get('samples', 0)} | rechazadas {self.bad_frames} | CRC {self.invalid_frame_counts.get('crc', 0)}"
            f" | pérdidas seq {counts.get('missing_samples', 0)} | Fs {'n/d' if rate is None else f'{rate:.1f} Hz'}"
            f" ({metrics['sample_rate_status']}) | actividad {activation} | calidad {quality}\n{thresholds}"
            + (f" | AVISO: {'; '.join(warnings_now)}" if warnings_now else "")
        )

    def _refresh(self, _frame: Any) -> tuple[Any, ...]:
        while True:
            try:
                packet = self.incoming.get_nowait()
            except queue.Empty:
                break
            self._process_packet(packet)

        now = time.monotonic()
        if self.active_writer is not None:
            if self.reader.failure_message is not None:
                self.reader_failure = self.reader.failure_message
                self._mark_integrity_issue("serial_error")
                self.stop_recording(False, "serial_error", cutoff_monotonic=now)
            elif self.reader.dropped_lines > self._session_queue_drops_at_start:
                self._mark_integrity_issue("host_queue_drop")
                self.stop_recording(False, "data_integrity_failure", cutoff_monotonic=now)
            elif self._session_integrity_reasons:
                self.stop_recording(False, "data_integrity_failure", cutoff_monotonic=now)
            elif self.last_valid_at is not None and now - self.last_valid_at > SERIAL_TIMEOUT_S:
                self.stop_recording(False, "serial_timeout", cutoff_monotonic=now)
            elif self.record_started is not None:
                protocol_end = self.record_started + sum(phase.duration_s for phase in self.active_phases)
                if now >= protocol_end:
                    self.stop_recording(True, "protocol_complete", cutoff_monotonic=protocol_end)
        if self.times and self.axes:
            latest = self.times[-1]
            x = [value - latest for value in self.times]
            for key, line in self.lines.items():
                line.set_data(x, list(self.curves[key]))
            self.axes[0].set_xlim(-PLOT_WINDOW_SECONDS, 0.05)
            for idx, keys in ((0, ("emg1_raw", "emg1_filtered")), (1, ("emg1_rms",)), (2, ("emg2_raw", "emg2_filtered")), (3, ("emg2_rms",))):
                observed = [value for key in keys for value in self.curves[key] if math.isfinite(value)]
                if observed:
                    low, high = min(observed), max(observed)
                    margin = max(0.05, (high - low) * 0.12, abs(high) * 0.03)
                    self.axes[idx].set_ylim(min(0.0, low - margin) if idx in (1, 3) else low - margin, high + margin)

        if self.active_writer is not None and self.record_started is not None:
            elapsed_now = max(0.0, time.monotonic() - self.record_started)
            position = protocol_position(self.active_phases, elapsed_now)
            if position is not None:
                phase = position.phase
                countdown = max(0.0, phase.duration_s - position.phase_elapsed_s)
                instruction = phase_instruction(phase, self.active_phases)
                trial = f"ensayo {position.global_trial_index}/{position.total_movements}" if position.global_trial_index else "calibración"
                if self.protocol_text is not None:
                    self.protocol_text.set_text(
                        f"{instruction} | {trial}, repetición {phase.repetition} | fase termina en {countdown:04.1f} s"
                        f" | semilla {self.seed} | total {elapsed_now:05.1f}/{position.total_duration_s:.1f} s | restan {position.remaining_s:05.1f} s"
                    )
                if self.progress_line is not None:
                    self.progress_line.set_data([0, position.progress], [0.5, 0.5])
                if self.figure is not None:
                    self.figure.suptitle(f"{phase.phase}: {phase.movement}")
        elif self.reader_failure:
            if self.protocol_text is not None:
                self.protocol_text.set_text(f"Lector detenido: {self.reader_failure}")
        elif self.last_sample is not None:
            if self.protocol_text is not None:
                self.protocol_text.set_text("Vista previa en vivo; pulse «Iniciar grabación» para crear CSV y JSON.")
        elif self._last_session_outcome and self.protocol_text is not None:
            self.protocol_text.set_text(self._last_session_outcome)
        if self.status is not None:
            self.status.set_text(self._status_text())
        return tuple(self.lines.values())

    def close(self, _event: Any = None) -> None:
        try:
            self.stop_recording(False, "window_closed")
        finally:
            self.reader.stop_event.set()
            try:
                self.serial_port.close()
            except Exception:
                pass
            if self.reader.is_alive():
                self.reader.join(timeout=1.5)

def list_serial_ports() -> list[str]:
    try:
        from serial.tools import list_ports
    except ImportError as exc:
        raise RuntimeError("Falta pyserial en el intérprete configurado; no se instala automáticamente") from exc
    return [f"{port.device}: {port.description}" for port in list_ports.comports()]


def friendly_serial_open_error(port: str, error: Exception) -> str:
    details = str(error)
    lowered = details.lower()
    if any(
        marker in lowered
        for marker in ("access is denied", "permissionerror", "resource busy", "device or resource busy", "being used by another process")
    ):
        return f"{port} está ocupado. Cierra el monitor serie u otra aplicación que lo esté usando y vuelve a intentar. ({details})"
    if any(marker in lowered for marker in ("file not found", "no such file", "cannot find the file")):
        return f"No se encontró {port}. Comprueba la conexión USB, el controlador de la placa y revisa --list-ports. ({details})"
    return f"No se pudo abrir {port}. Comprueba la conexión USB, el controlador y que el puerto siga disponible. ({details})"


def main(argv: list[str] | None = None) -> int:
    parser = build_argument_parser()
    args = parser.parse_args(argv)
    if args.list_ports:
        try:
            print("\n".join(list_serial_ports()) or "No se detectaron puertos seriales.")
            return 0
        except RuntimeError as exc:
            print(f"No se pudieron consultar los puertos: {exc}", file=sys.stderr)
            return 2
    if args.baud < 1:
        parser.error("--baud debe ser positivo")
    try:
        make_protocol(
            repetitions=args.repetitions, seed=args.seed,
            calibration_rest_s=args.calibration_rest_s, trial_rest_s=args.trial_rest_s,
            movement_s=args.movement_s, final_rest_s=args.final_rest_s,
        )
    except ValueError as exc:
        parser.error(f"Configuración del protocolo inválida: {exc}")
    try:
        import serial
    except ImportError as exc:
        print(f"Modo 1 requiere pyserial en el intérprete seleccionado: {exc}", file=sys.stderr)
        return 2
    try:
        candidates = None
        if not args.port:
            from serial.tools import list_ports
            candidates = list_ports.comports()
        details = resolve_launch_details(args, ports=candidates)
    except PortSelectionError as exc:
        print(f"Modo 1 no iniciado: {exc}", file=sys.stderr)
        return 2
    except (ValueError, EOFError) as exc:
        print(f"No se pudo leer la configuración de inicio: {exc}", file=sys.stderr)
        return 2
    try:
        serial_port = serial.Serial(details.port, args.baud, timeout=0.1)
    except Exception as exc:
        print(friendly_serial_open_error(details.port, exc), file=sys.stderr)
        return 2
    try:
        app = RecorderGUI(
            serial_port, details.port, details.participant_id, args.output, args.baud,
            repetitions=args.repetitions, calibration_rest_s=args.calibration_rest_s,
            trial_rest_s=args.trial_rest_s, movement_s=args.movement_s,
            final_rest_s=args.final_rest_s, seed=args.seed,
        )
        app.run()
        return 0
    except KeyboardInterrupt:
        print("Modo 1 cancelado por el usuario; se conserva la sesión como parcial si ya había iniciado.", file=sys.stderr)
        return 130
    except Exception as exc:
        import traceback
        print(f"No se pudo iniciar o mantener la interfaz del Modo 1 ({type(exc).__name__}): {exc}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        return 1
    finally:
        try:
            serial_port.close()
        except Exception:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
