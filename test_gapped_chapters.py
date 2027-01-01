"""Check chapter metadata that a conversion must not silently change."""

import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect chapter metadata.')
class GappedChapterTests(unittest.TestCase):
    def test_gap_long_unicode_title_and_comment(self):
        path = Path(__file__).parent / 'samples/extended/gapped-chapters.ffmeta'
        raw = subprocess.check_output([
            'ffprobe', '-v', 'error', '-f', 'ffmetadata', '-show_chapters',
            '-of', 'json', str(path),
        ], timeout=20)
        chapters = json.loads(raw)['chapters']
        self.assertEqual([(c['start'], c['end'], c['time_base']) for c in chapters],
                         [(0, 1000, '1/1000'), (2000, 3000, '1/1000')])
        self.assertEqual(chapters[0]['tags']['title'], 'مراجعة' * 55)
        self.assertEqual(chapters[0]['tags']['comment'], 'keep this chapter note')
        self.assertEqual(chapters[1]['tags']['title'], 'Second')


if __name__ == '__main__':
    unittest.main()
