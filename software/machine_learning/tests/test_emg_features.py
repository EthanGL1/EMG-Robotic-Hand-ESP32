"""Synthetic checks for trial-isolated EMG preprocessing."""

import unittest
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from emg_features import extraer_rasgos_repeticion

MODEL_SCRIPT = Path(__file__).resolve().parents[1] / "modelo_emg_torch.py"


class TrialIsolationTests(unittest.TestCase):
    def setUp(self) -> None:
        rng = np.random.default_rng(42)
        fs = 1000
        baseline = 1.0 * np.sin(2 * np.pi * 52 * np.arange(1600) / fs) + 0.03 * rng.normal(size=1600)
        movement_t = np.arange(3500) / fs
        movement = 0.7 * np.sin(2 * np.pi * 45 * movement_t) + 0.25 * np.sin(2 * np.pi * 88 * movement_t)
        movement += 0.05 * rng.normal(size=movement.size)
        adjacent = 2.0 * np.sin(2 * np.pi * 73 * np.arange(1800) / fs) + 0.1 * rng.normal(size=1800)
        self.signal = np.concatenate((baseline, movement, adjacent))
        self.rest_idx = np.arange(0, baseline.size)
        self.move_idx = np.arange(baseline.size, baseline.size + movement.size)
        self.adjacent_idx = np.arange(baseline.size + movement.size, self.signal.size)

    def test_features_are_finite_and_have_expected_width(self) -> None:
        features = extraer_rasgos_repeticion(self.signal, self.move_idx, self.rest_idx)
        self.assertEqual(features.shape, (15,))
        self.assertTrue(np.isfinite(features).all())

    def test_neighboring_repetition_cannot_change_trial_features(self) -> None:
        before = extraer_rasgos_repeticion(self.signal, self.move_idx, self.rest_idx)
        changed = self.signal.copy()
        changed[self.adjacent_idx] = np.linspace(-50_000.0, 50_000.0, len(self.adjacent_idx))
        after = extraer_rasgos_repeticion(changed, self.move_idx, self.rest_idx)
        np.testing.assert_array_equal(before, after)

    def test_short_segments_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            extraer_rasgos_repeticion(self.signal, self.move_idx[:2000], self.rest_idx)

    def test_training_script_uses_trial_isolated_extractor(self) -> None:
        source = MODEL_SCRIPT.read_text(encoding="utf-8")
        self.assertIn("extraer_rasgos_repeticion(df[c].to_numpy(float), idx, ridx, VENTANA, FS)", source)
        self.assertNotIn("senales = {c: preparar(df[c].to_numpy(float))", source)
        self.assertIn("df, canales_csv = normalize_legacy_csv(df)", source)
        self.assertIn("validate_cv_class_counts(Y, N_PLIEGUES)", source)


if __name__ == "__main__":
    unittest.main()
