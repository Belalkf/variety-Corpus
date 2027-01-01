"""Check the real damaged WebM header and its disclosed date removal."""
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).parent
SOURCE = ROOT / 'samples/extended/broken-drone-header.webm'


class BrokenDroneHeaderTests(unittest.TestCase):
    def test_header_and_date_removal(self):
        data = SOURCE.read_bytes()
        self.assertEqual(len(data), 741)
        self.assertEqual(sha256(data).hexdigest(), '2250264f2cd107fc82d4bf765568887fd2e89a3af63cae61fb7b6cbe6b9ee991')
        self.assertTrue(data.startswith(bytes.fromhex('1a45dfa3')))
        self.assertEqual(data[335:346], bytes.fromhex('ec89') + bytes(9))
        self.assertIn(b'V_VP8', data)
        self.assertNotIn(bytes.fromhex('446188'), data)
        notice = (ROOT / 'notices/broken-drone-header.md').read_text(encoding='utf-8')
        self.assertIn('CC BY-SA 4.0', notice)
        self.assertIn('Quahadi', notice)
        self.assertIn('11-byte element', notice)

    @unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the header.')
    def test_cannot_read_a_stream_from_the_broken_header(self):
        result = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(SOURCE)],
                                capture_output=True, timeout=15)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b'End of file', result.stderr)


if __name__ == '__main__':
    unittest.main()
