from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_release_manifests as builder


class TrackedFileInventoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.root = Path(self.temp_dir.name)
        self.manifest = self.root / "docs" / "PUBLIC_RELEASE_MANIFEST.csv"
        self.checksums = self.root / "SHA256SUMS.txt"
        (self.root / "docs").mkdir()
        (self.root / "data" / "raw_csv").mkdir(parents=True)
        (self.root / "tracked.txt").write_text("public content\n", encoding="utf-8")
        (self.root / "docs" / "known.md").write_text("tracked document\n", encoding="utf-8")
        (self.root / "data" / "raw_csv" / "emg_20261124_095357.csv").write_text("t_ms,mV\n", encoding="utf-8")
        (self.root / "private.csv").write_text("private recording\n", encoding="utf-8")
        (self.root / "recording.json").write_text("private metadata\n", encoding="utf-8")
        (self.root / "untracked.txt").write_text("not in the index\n", encoding="utf-8")
        (self.root / ".git").write_text("gitdir: private\n", encoding="utf-8")
        self.git_output = b".git\0data/raw_csv/emg_20261124_095357.csv\0docs/known.md\0private.csv\0recording.json\0tracked.txt\0"
        self.root_patch = patch.object(builder, "ROOT", self.root)
        self.manifest_patch = patch.object(builder, "MANIFEST", self.manifest)
        self.checksums_patch = patch.object(builder, "CHECKSUMS", self.checksums)
        for active in (self.root_patch, self.manifest_patch, self.checksums_patch):
            active.start()
            self.addCleanup(active.stop)

    def git_result(self):
        return SimpleNamespace(stdout=self.git_output)

    @patch.object(builder.subprocess, "run")
    def test_content_inventory_uses_only_git_tracked_files(self, run) -> None:
        run.return_value = self.git_result()

        files = builder.content_files()

        self.assertEqual(
            [path.relative_to(self.root).as_posix() for path in files],
            ["data/raw_csv/emg_20261124_095357.csv", "docs/known.md", "tracked.txt"],
        )
        run.assert_called_once()
        self.assertIn("ls-files", run.call_args.args[0])
        self.assertIn("--cached", run.call_args.args[0])

    @patch.object(builder.subprocess, "run")
    def test_manifest_and_checksums_share_the_same_tracked_inventory(self, run) -> None:
        run.return_value = self.git_result()

        files = builder.content_files()
        builder.write_manifest(files)
        builder.write_checksums(files)

        manifest = self.manifest.read_text(encoding="utf-8")
        checksum_paths = [line.split("  ", 1)[1] for line in self.checksums.read_text(encoding="utf-8").splitlines()]
        self.assertIn("docs/known.md", manifest)
        self.assertIn("tracked.txt", manifest)
        self.assertIn("data/raw_csv/emg_20261124_095357.csv", manifest)
        self.assertNotIn("private.csv", manifest)
        self.assertNotIn("recording.json", manifest)
        self.assertNotIn("untracked.txt", manifest)
        self.assertNotIn(".git", manifest)
        self.assertEqual(
            checksum_paths,
            ["data/raw_csv/emg_20261124_095357.csv", "docs/known.md", "docs/PUBLIC_RELEASE_MANIFEST.csv", "tracked.txt"],
        )

    def test_release_path_filter_allows_only_listed_inventory_csv_and_media(self) -> None:
        self.assertFalse(builder.is_public_release_path("docs/BOM.csv"))
        self.assertTrue(builder.is_public_release_path("data/raw_csv/emg_20261124_095357.csv"))
        self.assertTrue(builder.is_public_release_path("cad/stl/STL_derecha/Documentacion/Inventario_visual_STL.png"))
        self.assertTrue(builder.is_public_release_path("hardware/kicad/current_multigesture/esquematico_de_la_mano.pdf"))
        self.assertFalse(builder.is_public_release_path("docs/evidence/erc-report.pdf"))
        self.assertFalse(builder.is_public_release_path("sessions/session.csv"))
        self.assertFalse(builder.is_public_release_path("data/raw_csv/unlisted.csv"))
        self.assertFalse(builder.is_public_release_path("private/photo.jpg"))
        self.assertTrue(builder.is_public_release_path("data/processed_results/README.md"))
        self.assertFalse(builder.is_public_release_path(".venv-research/Lib/site-packages/package.py"))
        for path in (
            "software/mode1/RESULTADOS_PRUEBAS.md",
            "docs/checkpoints/CHECKPOINT_29_RECONCILIACION.md",
            "data/processed_results/metrics.csv",
            "data/processed_results/model.pt",
            "reports/kicad/erc.rpt",
            "software/logs/run.log",
            "private/coverage.xml",
        ):
            with self.subTest(path=path):
                self.assertFalse(builder.is_public_release_path(path))


if __name__ == "__main__":
    unittest.main()
