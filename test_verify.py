"""Check local Finder metadata without hiding unexpected samples."""

from pathlib import Path
import csv
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class VerifyTests(unittest.TestCase):
    def test_catalog_keeps_project_and_upstream_rights(self):
        source = Path(__file__).resolve().parent
        with (source / "catalog.tsv").open(encoding="utf-8", newline="") as stream:
            entries = list(csv.DictReader(stream, delimiter="\t"))
        self.assertTrue(any(row["notice"] == "LICENSE" for row in entries))
        for row in entries:
            if row["notice"] == "LICENSE":
                self.assertEqual(row["rights"], "MIT NON-AI")
            else:
                self.assertIn(row["rights"], {"MIT", "MIT NON-AI", "MIT NON-AI AND MIT", "CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "CC0-1.0 AND MIT", "Apache-2.0 AND CC0-1.0", "MIT NON-AI AND LittleCMS profile notice", "CC0-1.0 AND MIT NON-AI", "MIT NON-AI AND Bitstream Vera", "US public domain (USGS; edited)", "US public domain (USGS)"})
                if row["rights"] == "CC-BY-SA-4.0":
                    self.assertEqual(row["notice"], "notices/broken-drone-header.md")
                    notice = (source / row["notice"]).read_text()
                    self.assertIn("Quahadi", notice)
                    self.assertIn("https://creativecommons.org/licenses/by-sa/4.0/", notice)
                    self.assertIn("11-byte element", notice)
                if row["rights"] == "US public domain (USGS; edited)":
                    self.assertEqual(row["notice"], "notices/usgs-caddisflies.md")
                    notice = (source / row["notice"]).read_text()
                    self.assertIn("https://www.usgs.gov/media/videos/caddisflies-artificial-stream", notice)
                    self.assertIn("does not imply USGS endorsement", notice)
                if row["rights"] == "US public domain (USGS)":
                    self.assertEqual(row["notice"], "notices/usgs-sacramento-boat.md")
                    notice = (source / row["notice"]).read_text()
                    self.assertIn("https://www.usgs.gov/media/videos/boat-near-sacramento", notice)
                    self.assertIn("does not endorse", notice)
                if row["rights"] == "MIT NON-AI":
                    self.assertIn("../LICENSE", (source / row["notice"]).read_text())
                if row["rights"] == "MIT NON-AI AND MIT":
                    notice = (source / row["notice"]).read_text()
                    self.assertIn("../LICENSE", notice)
                    if row["notice"] == "notices/pypng-MIT.txt":
                        self.assertIn("PyPNG 0.20220715.0", notice)
                        self.assertIn("LICENCE (MIT)", notice)
                    else:
                        self.assertEqual(row["notice"], "notices/formula-audit-workbooks.md")
                        self.assertIn("workbook-synthetic-cc0.md", notice)
                        self.assertIn("openpyxl-LICENSE.txt", (source / "notices/workbook-synthetic-cc0.md").read_text())
                        self.assertTrue((source / "notices/openpyxl-LICENSE.txt").is_file())
                if row["rights"] == "MIT NON-AI AND Bitstream Vera":
                    self.assertEqual(row["notice"], "notices/german-mixed-ocr.md")
                    self.assertIn("dejavu-LICENSE.txt", (source / row["notice"]).read_text())
                    self.assertTrue((source / "notices/dejavu-LICENSE.txt").is_file())
                if row["rights"] == "MIT NON-AI AND LittleCMS profile notice":
                    self.assertIn(row["notice"], {"notices/srgb-field-chart.md", "notices/apng-icc-timing.md"})
                    notice = (source / row["notice"]).read_text()
                    self.assertIn("../LICENSE", notice)
                    if row["notice"] == "notices/apng-icc-timing.md":
                        self.assertIn("srgb-field-chart.md", notice)
                    self.assertIn("No copyright, use freely", (source / "notices/srgb-field-chart.md").read_text())
                if row["rights"] == "CC0-1.0 AND MIT NON-AI":
                    self.assertEqual(row["notice"], "notices/vfr-impulse-audio.md")
                if row["rights"] == "Apache-2.0 AND CC0-1.0":
                    notice = (source / row["notice"]).read_text()
                    self.assertIn("portone-apache-2.0.txt", notice)
                    self.assertTrue((source / "notices/portone-apache-2.0.txt").is_file())
                if row["rights"] == "CC0-1.0 AND MIT":
                    notice = (source / row["notice"]).read_text()
                    licenses = {".docx": "python-docx-LICENSE.txt", ".xlsx": "openpyxl-LICENSE.txt"}
                    name = licenses[Path(row["path"]).suffix]
                    self.assertIn(name, notice)
                    self.assertTrue((source / "notices" / name).is_file())

    def test_finder_metadata_is_ignored_but_unknown_sample_fails(self):
        source = Path(__file__).resolve().parent
        with TemporaryDirectory(prefix="variety-verify-") as temporary:
            root = Path(temporary) / "corpus"
            shutil.copytree(source, root, ignore=shutil.ignore_patterns(".git", ".DS_Store", "__pycache__"))
            metadata = root / "samples" / "structure" / ".DS_Store"
            metadata.write_bytes(b"Finder metadata")
            result = subprocess.run([sys.executable, str(root / "verify.py")], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            (metadata.parent / "unexpected.txt").write_text("unexpected", encoding="utf-8")
            result = subprocess.run([sys.executable, str(root / "verify.py")], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Each sample must have exactly one catalog row", result.stderr)

    def test_missing_or_unknown_rights_and_provenance_fail(self):
        source = Path(__file__).resolve().parent
        with TemporaryDirectory(prefix="variety-rights-") as temporary:
            root = Path(temporary) / "corpus"
            shutil.copytree(source, root, ignore=shutil.ignore_patterns(".git", ".DS_Store", "__pycache__"))
            catalog = root / "catalog.tsv"
            with catalog.open(encoding="utf-8", newline="") as stream:
                reader = csv.DictReader(stream, delimiter="\t")
                fields, entries = reader.fieldnames, list(reader)
            for field, value in (("rights", ""), ("rights", "unknown"), ("rights", "TBD"),
                                 ("provenance", " "), ("provenance", "—")):
                with self.subTest(field=field, value=value):
                    rows = [dict(entry) for entry in entries]
                    rows[0][field] = value
                    with catalog.open("w", encoding="utf-8", newline="") as stream:
                        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
                        writer.writeheader()
                        writer.writerows(rows)
                    result = subprocess.run([sys.executable, str(root / "verify.py")], capture_output=True, text=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("rights and provenance", result.stderr)

            data = catalog.read_text(encoding="utf-8")
            catalog.write_text(data.replace("\tupstream\n", "\n", 1), encoding="utf-8")
            result = subprocess.run([sys.executable, str(root / "verify.py")], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("catalog columns", result.stderr)


if __name__ == "__main__":
    unittest.main()
