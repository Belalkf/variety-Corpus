"""Check local Finder metadata without hiding unexpected samples."""

from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class VerifyTests(unittest.TestCase):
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
