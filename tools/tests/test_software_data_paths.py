from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


class ProjectDataPathTests(unittest.TestCase):
    def test_shared_paths_resolve_to_repository_data_directories(self):
        import sys

        sys.path.insert(0, str(ROOT / "software"))
        from project_paths import PROCESSED_RESULTS_DIR, RAW_DATA_DIR

        self.assertEqual(RAW_DATA_DIR, ROOT / "data" / "raw_csv")
        self.assertEqual(PROCESSED_RESULTS_DIR, ROOT / "data" / "processed_results")

    def test_legacy_acquisition_tools_use_shared_raw_data_path(self):
        for relative in (
            "software/acquisition/grabar_emg_v2.py",
            "software/experimental_protocols/grabar_abrir_cerrar.py",
            "software/experimental_protocols/owo_multimovement_gui.py",
        ):
            with self.subTest(script=relative):
                source = (ROOT / relative).read_text(encoding="utf-8")
                self.assertIn("from project_paths import RAW_DATA_DIR", source)

    def test_model_defaults_to_raw_data_and_writes_derived_files_to_results(self):
        source = (ROOT / "software/machine_learning/modelo_emg_torch.py").read_text(encoding="utf-8")
        self.assertIn("from project_paths import PROCESSED_RESULTS_DIR, RAW_DATA_DIR", source)
        self.assertIn("PROCESSED_RESULTS_DIR.mkdir", source)
        self.assertIn("RAW_DATA_DIR.glob", source)


if __name__ == "__main__":
    unittest.main()
