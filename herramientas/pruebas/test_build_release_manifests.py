from __future__ import annotations

import csv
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
        self.manifest = self.root / "documentacion" / "MANIFIESTO_DE_PUBLICACION.csv"
        self.checksums = self.root / "SHA256SUMS.txt"
        (self.root / "documentacion").mkdir()
        (self.root / "datos" / "datos_originales").mkdir(parents=True)
        (self.root / "tracked.txt").write_text("public content\n", encoding="utf-8")
        (self.root / "documentacion" / "known.md").write_text("tracked document\n", encoding="utf-8")
        (self.root / "datos" / "datos_originales" / "registro_local.csv").write_text("t_ms,mV\n", encoding="utf-8")
        (self.root / "private.csv").write_text("private recording\n", encoding="utf-8")
        (self.root / "recording.json").write_text("private metadatos\n", encoding="utf-8")
        (self.root / "untracked.txt").write_text("not in the index\n", encoding="utf-8")
        (self.root / ".git").write_text("gitdir: private\n", encoding="utf-8")
        self.git_output = b".git\0datos/datos_originales/registro_local.csv\0documentacion/known.md\0private.csv\0recording.json\0tracked.txt\0"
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
            ["documentacion/known.md", "tracked.txt"],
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
        self.assertIn("documentacion/known.md", manifest)
        self.assertIn("tracked.txt", manifest)
        self.assertNotIn("datos/datos_originales/registro_local.csv", manifest)
        self.assertNotIn("private.csv", manifest)
        self.assertNotIn("recording.json", manifest)
        self.assertNotIn("untracked.txt", manifest)
        self.assertNotIn(".git", manifest)
        self.assertEqual(
            checksum_paths,
            ["documentacion/known.md", "documentacion/MANIFIESTO_DE_PUBLICACION.csv", "tracked.txt"],
        )

    def test_release_path_filter_allows_only_listed_inventory_csv_and_media(self) -> None:
        self.assertFalse(builder.is_public_release_path("documentacion/BOM.csv"))
        self.assertFalse(builder.is_public_release_path("datos/datos_originales/registro_local.csv"))
        self.assertTrue(builder.is_public_release_path("diseno_3d/mano_derecha/documentacion/Inventario_visual_STL.png"))
        self.assertTrue(builder.is_public_release_path("electronica/kicad/control_multigesto/esquematico_de_la_mano.pdf"))
        self.assertTrue(builder.is_public_release_path("documentacion/figuras/cortes_transversales_stl.png"))
        self.assertFalse(builder.is_public_release_path("datos/datos_originales/registro_original.csv"))
        self.assertTrue(builder.is_public_release_path("datos/muestras_equilibradas/muestras/M01_R01.csv"))
        self.assertFalse(builder.is_public_release_path("documentacion/evidence/erc-report.pdf"))
        self.assertFalse(builder.is_public_release_path("sessions/session.csv"))
        self.assertFalse(builder.is_public_release_path("datos/datos_originales/unlisted.csv"))
        self.assertFalse(builder.is_public_release_path("private/photo.jpg"))
        self.assertTrue(builder.is_public_release_path("datos/resultados/README.md"))
        self.assertFalse(builder.is_public_release_path(".venv-analisis/Lib/site-packages/package.py"))
        for path in (
            "software/modo_1/RESULTADOS_PRUEBAS.md",
            "documentacion/checkpoints/CHECKPOINT_29_RECONCILIACION.md",
            "datos/resultados/metrics.csv",
            "datos/resultados/model.pt",
            "reports/kicad/erc.rpt",
            "software/logs/run.log",
            "private/coverage.xml",
        ):
            with self.subTest(path=path):
                self.assertFalse(builder.is_public_release_path(path))

    def test_check_generated_files_detects_stale_outputs_without_rewriting_them(self) -> None:
        run = patch.object(builder.subprocess, "run", return_value=self.git_result())
        with run:
            files = builder.content_files()
        builder.write_manifest(files)
        builder.write_checksums(files)
        self.assertEqual(builder.check_generated_files(files), [])

        old_checksums = self.checksums.read_bytes()
        self.manifest.write_text("stale\n", encoding="utf-8")
        problems = builder.check_generated_files(files)

        self.assertIn("documentacion/MANIFIESTO_DE_PUBLICACION.csv is missing or out of date", problems)
        self.assertEqual(self.checksums.read_bytes(), old_checksums)

        self.checksums.write_text("stale\n", encoding="utf-8")
        problems = builder.check_generated_files(files)
        self.assertIn("SHA256SUMS.txt is missing or out of date", problems)
        self.assertEqual(self.checksums.read_text(encoding="utf-8"), "stale\n")


class HumanDataRightsClassificationTests(unittest.TestCase):
    def test_only_balanced_subsamples_are_marked_as_owner_confirmed(self) -> None:
        classification, rights, destination, _notes = builder.classify(
            "datos/muestras_equilibradas/muestras/M01_R01.csv"
        )
        self.assertEqual(classification, "HUMAN_ORIGIN_DATA_RIGHTS_OWNER_CONFIRMED")
        self.assertIn("confirma", rights)
        self.assertEqual(destination, "PUBLIC_PACKAGE_OWNER_CONFIRMED")
        self.assertFalse(builder.is_public_release_path("datos/datos_originales/registro_dual.csv"))


class BalancedSampleParticipantAssignmentTests(unittest.TestCase):
    def test_public_sample_inventory_assigns_twelve_samples_to_each_pseudonym(self) -> None:
        self.assertEqual(len(builder.BALANCED_SAMPLE_FILES), 24)
        for sample in range(1, 25):
            record = (sample - 1) // 4 + 1
            participant = "P01" if record <= 3 else "P02"
            path = f"datos/muestras_equilibradas/muestras/M{sample:02d}_R{record:02d}.csv"
            with self.subTest(sample=sample):
                self.assertIn(path, builder.BALANCED_SAMPLE_FILES)
                self.assertIn(participant, builder.BALANCED_SAMPLE_FILES[path])

    def test_recording_crosswalk_has_three_origins_per_participant(self) -> None:
        self.assertEqual(
            [record for record, participant in builder.RECORD_PARTICIPANT.items() if participant == "P01"],
            ["R01", "R02", "R03"],
        )
        self.assertEqual(
            [record for record, participant in builder.RECORD_PARTICIPANT.items() if participant == "P02"],
            ["R04", "R05", "R06"],
        )

    def test_enriched_manifests_have_twelve_samples_and_all_segments_assigned(self) -> None:
        data_root = builder.ROOT / "datos" / "muestras_equilibradas"
        with (data_root / "manifest_muestras.csv").open(encoding="utf-8", newline="") as stream:
            samples = list(csv.DictReader(stream))
        with (data_root / "registros_origen.csv").open(encoding="utf-8", newline="") as stream:
            recordings = list(csv.DictReader(stream))
        with (data_root / "manifest_ensayos.csv").open(encoding="utf-8", newline="") as stream:
            segments = list(csv.DictReader(stream))

        sample_counts = {}
        for row in samples:
            participant = row["participante_id_asignado"]
            sample_counts[participant] = sample_counts.get(participant, 0) + 1
            self.assertEqual(row["participante_id"], "no_confirmado")
            self.assertEqual(row["participante_id_asignado"], builder.RECORD_PARTICIPANT[row["registro_origen"]])

        self.assertEqual(sample_counts, {"P01": 12, "P02": 12})
        self.assertEqual(len(recordings), 6)
        self.assertEqual(len(segments), 672)
        self.assertTrue(all(row["participante_id_asignado"] in {"P01", "P02"} for row in segments))


if __name__ == "__main__":
    unittest.main()
