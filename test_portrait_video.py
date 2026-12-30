"""Check the real video case keeps its unusual display shape."""

import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect video streams.')
class PortraitVideoTests(unittest.TestCase):
    def test_silent_video_has_non_square_pixels(self):
        path = Path(__file__).parent / 'samples/extended/foggy-sunrise-portrait.webm'
        result = subprocess.run(
            ['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)],
            check=True, capture_output=True, text=True, timeout=30,
        )
        streams = json.loads(result.stdout)['streams']
        self.assertEqual([stream['codec_type'] for stream in streams], ['video'])
        video = streams[0]
        self.assertEqual(video['codec_name'], 'vp9')
        self.assertEqual(video['sample_aspect_ratio'], '76:135')
        self.assertEqual(video['display_aspect_ratio'], '76:135')


if __name__ == '__main__':
    unittest.main()
