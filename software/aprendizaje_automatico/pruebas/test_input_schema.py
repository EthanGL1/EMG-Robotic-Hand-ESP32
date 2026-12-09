"""Input schema and stratified-fold preflight checks for the offline trainer."""

import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from input_schema import normalize_legacy_csv, validate_cv_class_counts

MODEL_SCRIPT = Path(__file__).resolve().parents[1] / "modelo_emg_torch.py"


class InputSchemaTests(unittest.TestCase):
    def test_accepts_historical_single_channel_csv(self):
        frame, channels = normalize_legacy_csv(
            pd.DataFrame({"etiqueta": ["reposo"], "repeticion": [1], "mV": [0.1]})
        )
        self.assertEqual(channels, ["mV"])
        self.assertIn("mV", frame.columns)

    def test_accepts_and_normalizes_historical_dual_channel_csv(self):
        frame, channels = normalize_legacy_csv(
            pd.DataFrame(
                {
                    "etiqueta": ["puño"],
                    "repeticion": [1],
                    "flexores_mV": [0.1],
                    "extensores_mV": [0.2],
                }
            )
        )
        self.assertEqual(channels, ["mV", "mV_ext"])
        self.assertEqual(frame.loc[0, "mV"], 0.1)
        self.assertEqual(frame.loc[0, "mV_ext"], 0.2)

    def test_rejects_d3_v3_without_automatic_label_mapping(self):
        frame = pd.DataFrame(
            {"movement": ["open"], "repetition": [1], "emg1_mV": [0.1], "emg2_mV": [0.2]}
        )
        with self.assertRaisesRegex(ValueError, "No se convierten automáticamente"):
            normalize_legacy_csv(frame)

    def test_command_line_reports_d3_v3_schema_without_traceback(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "d3_v3.csv"
            csv_path.write_text(
                "movement,repetition,emg1_mV,emg2_mV\nopen,1,0.1,0.2\n",
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, "-B", str(MODEL_SCRIPT), str(csv_path)],
                check=False,
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("Error de esquema CSV", result.stderr)
        self.assertIn("No se convierten automáticamente", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_rejects_missing_legacy_metadata(self):
        with self.assertRaisesRegex(ValueError, "etiqueta y repeticion"):
            normalize_legacy_csv(pd.DataFrame({"mV": [0.1]}))

    def test_rejects_incomplete_dual_channel_pair(self):
        frame = pd.DataFrame({"etiqueta": ["puño"], "repeticion": [1], "flexores_mV": [0.1]})
        with self.assertRaisesRegex(ValueError, "requiere ambas columnas"):
            normalize_legacy_csv(frame)

    def test_rejects_multiple_movement_labels_in_one_repetition(self):
        frame = pd.DataFrame(
            {"etiqueta": ["puño", "indice"], "repeticion": [1, 1], "mV": [0.1, 0.2]}
        )
        with self.assertRaisesRegex(ValueError, "un solo movimiento"):
            normalize_legacy_csv(frame)

    def test_rejects_missing_metadata_values_and_invalid_signal_values(self):
        frame = pd.DataFrame(
            {
                "etiqueta": ["puño", None],
                "repeticion": [1, 1],
                "mV": [0.1, 0.2],
                "mV_ext": [0.3, 0.4],
            }
        )
        with self.assertRaisesRegex(ValueError, "deben estar completos"):
            normalize_legacy_csv(frame)
        frame.loc[1, "etiqueta"] = "puño"
        frame.loc[1, "mV_ext"] = float("nan")
        with self.assertRaisesRegex(ValueError, "no numéricos, faltantes o infinitos"):
            normalize_legacy_csv(frame)

    def test_rejects_empty_csv(self):
        frame = pd.DataFrame(columns=["etiqueta", "repeticion", "mV"])
        with self.assertRaisesRegex(ValueError, "no contiene filas"):
            normalize_legacy_csv(frame)


class CrossValidationPreflightTests(unittest.TestCase):
    def test_accepts_enough_repetitions_per_class(self):
        validate_cv_class_counts(["puño"] * 4 + ["reposo"] * 4, 4)

    def test_rejects_empty_or_single_class_labels(self):
        with self.assertRaisesRegex(ValueError, "No se extrajeron"):
            validate_cv_class_counts([], 4)
        with self.assertRaisesRegex(ValueError, "al menos dos clases"):
            validate_cv_class_counts(["puño"] * 8, 4)

    def test_rejects_class_with_too_few_repetitions_for_fold_count(self):
        with self.assertRaisesRegex(ValueError, "al menos 4 repeticiones"):
            validate_cv_class_counts(["puño"] * 4 + ["reposo"] * 3, 4)


if __name__ == "__main__":
    unittest.main()
