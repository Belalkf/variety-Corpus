"""The BEA rendering recipe refuses existing destinations and links."""
from pathlib import Path
import os
import subprocess
import tempfile
import unittest

RECIPE = Path(__file__).parent / 'recipes/bea-gdp-2019-ocr-page.sh'


class BeaRecipeSafetyTests(unittest.TestCase):
    def test_existing_file_and_dangling_link_are_never_replaced(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            bin_dir = root / 'bin'
            bin_dir.mkdir()
            (bin_dir / 'shasum').write_text('#!/bin/sh\necho 403c4057dd98e416c01564be378656fab6c86c3705de89be26a9bf42e8d0b30e\n')
            (bin_dir / 'pdftoppm').write_text('#!/bin/sh\nfor last do :; done\ncase "$last" in *.pdf) printf fake-png;; *) printf fake-png > "$last.png";; esac\n')
            for executable in bin_dir.iterdir(): executable.chmod(0o755)
            source = root / 'source.pdf'
            source.write_bytes(b'fictional source')
            prefix = root / 'result'
            target = root / 'result.png'
            env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ['PATH'])
            def run():
                return subprocess.run(['sh', str(RECIPE), str(source), str(prefix)],
                                      env=env, capture_output=True, timeout=15)
            target.write_bytes(b'keep')
            self.assertNotEqual(run().returncode, 0)
            self.assertEqual(target.read_bytes(), b'keep')
            target.unlink()
            link_destination = root / 'missing'
            target.symlink_to(link_destination)
            self.assertNotEqual(run().returncode, 0)
            self.assertTrue(target.is_symlink())
            self.assertFalse(link_destination.exists())
            target.unlink()
            result = run()
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
            self.assertEqual(target.read_bytes(), b'fake-png')
            self.assertEqual(source.read_bytes(), b'fictional source')


if __name__ == '__main__':
    unittest.main()
