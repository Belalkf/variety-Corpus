"""Keep the natural-scene AV1 clip distinct from generated HDR patterns."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class GaripIslandsVideoTests(unittest.TestCase):
    def test_silent_av1_declares_hlg_and_wide_color(self):
        path = Path(__file__).parent / 'samples/extended/garip-islands-boat.webm'
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)], timeout=20)
        streams = json.loads(raw)['streams']
        self.assertEqual(len(streams), 1)
        video = streams[0]
        self.assertEqual((video['codec_type'], video['codec_name'], video['width'], video['height']), ('video', 'av1', 1920, 1080))
        self.assertEqual((video['color_primaries'], video['color_transfer'], video['color_space']), ('bt2020', 'arib-std-b67', 'bt2020nc'))


if __name__ == '__main__':
    unittest.main()
