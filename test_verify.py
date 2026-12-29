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
                self.assertIn(row["rights"], {"MIT", "CC0-1.0", "CC-BY-4.0", "CC0-1.0 AND MIT"})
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


if __name__ == "__main__":
    unittest.main()
