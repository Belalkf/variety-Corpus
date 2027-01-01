"""Two-output recipes protect both destinations and the corpus originals."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from openpyxl import load_workbook

ROOT = Path(__file__).parent
CASES = (
    ('pcm-impulse-check.py', 'extended', ('pcm-impulse-check.wav', 'pcm-impulse-metadata.wav')),
    ('workbook-error-type-pair.py', 'workshop-documents', ('workbook-result-error.xlsx', 'workbook-result-text.xlsx')),
)


class GeneratedPairSafetyTests(unittest.TestCase):
    def test_requires_output_and_preflights_both_destinations(self):
        for recipe, folder, names in CASES:
            with self.subTest(recipe=recipe), tempfile.TemporaryDirectory() as work:
                root = Path(work)
                script = root / 'recipes' / recipe
                script.parent.mkdir()
                shutil.copyfile(ROOT / 'recipes' / recipe, script)
                originals = root / 'samples' / folder
                originals.mkdir(parents=True)
                for name in names: (originals / name).write_bytes(b'protected corpus output')
                destination = root / 'output'
                destination.mkdir()
                def run(*args):
                    return subprocess.run([sys.executable, str(script), *map(str, args)],
                                          capture_output=True, timeout=30)
                self.assertNotEqual(run().returncode, 0)
                for name in names: self.assertEqual((originals / name).read_bytes(), b'protected corpus output')
                for name in names:
                    existing = destination / name
                    existing.write_bytes(b'protected destination')
                    self.assertNotEqual(run(destination).returncode, 0)
                    self.assertEqual(existing.read_bytes(), b'protected destination')
                    self.assertEqual(list(destination.iterdir()), [existing])
                    existing.unlink()
                    existing.symlink_to(destination / 'missing')
                    self.assertNotEqual(run(destination).returncode, 0)
                    self.assertTrue(existing.is_symlink())
                    self.assertEqual(list(destination.iterdir()), [existing])
                    existing.unlink()
                result = run(destination)
                self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
                if recipe.startswith('pcm-'):
                    for name in names:
                        self.assertEqual((destination / name).read_bytes(), (ROOT / 'samples' / folder / name).read_bytes())
                    with wave.open(str(destination / names[0]), 'rb') as sound:
                        self.assertEqual((sound.getnchannels(), sound.getsampwidth(), sound.getnframes()), (2, 3, 96000))
                else:
                    for name, kind in zip(names, ('e', 's')):
                        book = load_workbook(destination / name)
                        self.assertEqual((book['Results']['B2'].value, book['Results']['B2'].data_type), ('#DIV/0!', kind))
                        book.close()
                for name in names: self.assertEqual((originals / name).read_bytes(), b'protected corpus output')


if __name__ == '__main__':
    unittest.main()
