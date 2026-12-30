"""Keep the deliberate partial-video failure distinct from a broken header."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe') and shutil.which('ffmpeg'), 'Install FFmpeg tools to inspect the video.')
class TruncatedVideoTests(unittest.TestCase):
    def test_readable_streams_do_not_make_the_video_complete(self):
        path = Path(__file__).parent / 'samples/extended/truncated-video.mp4'
        probe = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'json', str(path)], timeout=20)
        self.assertIn('video', [s['codec_type'] for s in json.loads(probe)['streams']])
        decoded = subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(path), '-map', '0:v:0', '-f', 'null', '-'], capture_output=True, timeout=20)
        self.assertNotEqual(decoded.returncode, 0)


if __name__ == '__main__':
    unittest.main()
