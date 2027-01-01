"""Image recipes must write only to a new, explicitly chosen file."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from PIL import Image

ROOT = Path(__file__).parent
CASES = (
    ('transparent-dashboard.py', 'structure', 'transparent-dashboard.png', 'RGBA'),
    ('srgb-field-chart.py', 'extended', 'srgb-field-chart.jpg', 'RGB'),
)


class GeneratedRecipeSafetyTests(unittest.TestCase):
    def test_requires_output_and_refuses_existing_file_and_link(self):
        for recipe, folder, name, mode in CASES:
            with self.subTest(recipe=recipe), tempfile.TemporaryDirectory() as work:
                root = Path(work)
                script = root / 'recipes' / recipe
                script.parent.mkdir()
                shutil.copyfile(ROOT / 'recipes' / recipe, script)
                original = root / 'samples' / folder / name
                original.parent.mkdir(parents=True)
                original.write_bytes(b'protected corpus output')
                output = root / name
                def run(*args):
                    return subprocess.run([sys.executable, str(script), *map(str, args)],
                                          capture_output=True, timeout=30)
                self.assertNotEqual(run().returncode, 0)
                self.assertEqual(original.read_bytes(), b'protected corpus output')
                output.write_bytes(b'protected destination')
                self.assertNotEqual(run(output).returncode, 0)
                self.assertEqual(output.read_bytes(), b'protected destination')
                output.unlink()
                output.symlink_to(root / 'missing')
                self.assertNotEqual(run(output).returncode, 0)
                self.assertTrue(output.is_symlink())
                output.unlink()
                result = run(output)
                self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
                with Image.open(output) as image:
                    self.assertEqual((image.mode, image.size), (mode, (960, 600)))
                    if mode == 'RGB':
                        self.assertTrue(image.info.get('icc_profile'))
                        self.assertEqual(image.info.get('dpi'), (300, 300))
                    else:
                        self.assertLess(image.getextrema()[3][0], 255)
                self.assertEqual(original.read_bytes(), b'protected corpus output')


if __name__ == '__main__':
    unittest.main()
