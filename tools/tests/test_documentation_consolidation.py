from __future__ import annotations

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[2]
RETIRED_PATHS = (
    "hardware/kicad/baseline/hand_control.kicad_pro",
    "hardware/kicad/baseline/hand_control.kicad_sch",
    "hardware/kicad/alternate_no_lo/hand_control_no_lo.kicad_sch",
    "docs/CODE_AVAILABILITY.md",
    "docs/ENGINEERING_PILLARS.md",
    "docs/HISTORICAL_VERSION_TRACEABILITY.md",
    "docs/PROJECT_STATUS.md",
    "docs/RESTORE.md",
    "docs/SOFTWARE_MODES.md",
    "docs/diagrams/system-architecture.md",
    "cad/stl/STL_derecha/README.txt",
    "cad/stl/STL_derecha/Documentacion/Guia_impresion_y_montaje.txt",
)
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")


class DocumentationConsolidationTests(unittest.TestCase):
    def test_requested_duplicates_are_not_in_the_active_tree(self) -> None:
        for relative in RETIRED_PATHS:
            with self.subTest(path=relative):
                self.assertFalse((ROOT / relative).exists())

    def test_unique_firmware_provenance_is_preserved(self) -> None:
        scientific = (ROOT / "docs" / "SCIENTIFIC_STATUS.md").read_text(encoding="utf-8")
        for detail in (
            "2936ed0d1b4000f90744262fc04abe9a587568ee",
            "7DDE591F814926AF29CE57D8F5196C8C031A27801D86DD025995982FABC8EBF7",
            "firmware/mode3/v4_baseline/mano_abrir_cerrar_v4_latency/",
        ):
            with self.subTest(detail=detail):
                self.assertIn(detail, scientific)

    def test_historical_kicad_hashes_and_recovery_are_documented(self) -> None:
        document = (ROOT / "hardware" / "kicad" / "README.md").read_text(encoding="utf-8")
        for detail in (
            "969B3A1CA2541D079CA1C9ADCD73D752287C581EB466B2A1E41CA7B85F26C5A4",
            "7C9B3740C02A50D9370E7E7D3318095371910BC564DA085CFDAC3C2FC6647B95",
            "C2B6E3F29E7B67F166E9390DCA217D015E2BEC7764F629648761B27F7D946924",
            "git show 1c4d2f5b1e874b439b95e684389cd0a9bb2f3b9c:",
        ):
            with self.subTest(detail=detail):
                self.assertIn(detail, document)

    def test_stl_estimates_are_clearly_unverified(self) -> None:
        document = (ROOT / "cad" / "stl" / "README.md").read_text(encoding="utf-8")
        self.assertIn("632,246 g", document)
        self.assertIn("no son un perfil validado", document)
        self.assertIn("no se midieron de nuevo", document)

    def test_markdown_links_do_not_point_to_retired_files(self) -> None:
        retired = {Path(path).as_posix().casefold() for path in RETIRED_PATHS}
        markdown_files = [ROOT / "README.md"]
        for directory in ("docs", "firmware", "hardware", "cad", "software"):
            markdown_files.extend((ROOT / directory).rglob("*.md"))

        for source in markdown_files:
            if not source.is_file():
                continue
            text = source.read_text(encoding="utf-8", errors="replace")
            for match in MARKDOWN_LINK.finditer(text):
                target = match.group(1).split(maxsplit=1)[0].strip("<>")
                parts = urlsplit(target)
                if parts.scheme or not parts.path:
                    continue
                destination = (source.parent / unquote(parts.path)).resolve()
                try:
                    relative = destination.relative_to(ROOT.resolve()).as_posix().casefold()
                except ValueError:
                    continue
                with self.subTest(source=source.relative_to(ROOT), target=target):
                    self.assertNotIn(relative, retired)


if __name__ == "__main__":
    unittest.main()
