"""The image comparison recipes never overwrite an existing output."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageChops

ROOT = Path(__file__).parent
CASES = (
    ('orientation-normalized.py', 'structure', 'rotated-exif.jpg', 'rotated-exif-normalized.png'),
    ('gif-timing-changed.py', 'extended', 'moving-marker.gif', 'moving-marker-timing-changed.gif'),
    ('motion-loop-changed.py', 'extended', 'motion-bars.webp', 'motion-bars-loop-changed.webp'),
    ('motion-timing-changed.py', 'extended', 'motion-bars.webp', 'motion-bars-timing-changed.webp'),
)


class PairRecipeSafetyTest(unittest.TestCase):
    def test_requires_output_and_never_replaces_files_or_links(self):
        for recipe, folder, input_name, output_name in CASES:
            with self.subTest(recipe=recipe), tempfile.TemporaryDirectory() as work:
                root = Path(work)
                script = root / 'recipes' / recipe
                script.parent.mkdir()
                shutil.copyfile(ROOT / 'recipes' / recipe, script)
                sample = root / 'samples' / folder
                sample.mkdir(parents=True)
                shutil.copyfile(ROOT / 'samples' / folder / input_name, sample / input_name)
                # Old versions wrote here even with no destination: protect a copy, not the corpus.
                protected = sample / output_name
                protected.write_bytes(b'protected corpus output')
                destination = root / 'output'
                destination.mkdir()
                def run(*args):
                    return subprocess.run([sys.executable, str(script), *map(str, args)],
                                          capture_output=True, timeout=15)
                self.assertNotEqual(run().returncode, 0)
                self.assertNotEqual(run(root / 'missing-directory').returncode, 0)
                self.assertFalse((root / 'missing-directory').exists())
                self.assertEqual(protected.read_bytes(), b'protected corpus output')
                existing = destination / output_name
                existing.write_bytes(b'protected destination')
                self.assertNotEqual(run(destination).returncode, 0)
                self.assertEqual(existing.read_bytes(), b'protected destination')
                existing.unlink()
                existing.symlink_to(destination / 'missing')
                self.assertNotEqual(run(destination).returncode, 0)
                self.assertTrue(existing.is_symlink())
                existing.unlink()
                result = run(destination)
                self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
                expected = ROOT / 'samples' / folder / output_name
                if output_name.endswith(('.gif', '.webp')):
                    self.assertEqual(existing.read_bytes(), expected.read_bytes())
                else:
                    with Image.open(existing) as generated, Image.open(expected) as known:
                        self.assertEqual(generated.size, known.size)
                        self.assertFalse(generated.info)
                        self.assertIsNone(ImageChops.difference(generated, known).getbbox())
                self.assertEqual(protected.read_bytes(), b'protected corpus output')


if __name__ == '__main__':
    unittest.main()
