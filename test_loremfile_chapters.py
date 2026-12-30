"""Check the upstream chaptered video retains its chapter structure."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class LoremfileChapterVideoTests(unittest.TestCase):
    def test_video_audio_and_three_chapters(self):
        path = Path(__file__).parent / 'samples/containers-and-config/loremfile-three-chapters.mkv'
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_chapters', '-of', 'json', str(path)], timeout=20)
        data = json.loads(raw)
        self.assertEqual([(s['codec_type'], s['codec_name']) for s in data['streams']], [('video', 'h264'), ('audio', 'aac')])
        self.assertEqual([round(float(c['start_time']), 3) for c in data['chapters']], [0.0, 1.666, 3.332])


if __name__ == '__main__':
    unittest.main()
