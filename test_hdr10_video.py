"""Keep the controlled HDR case distinct from SDR video."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect HDR metadata.')
class Hdr10VideoTests(unittest.TestCase):
    def test_silent_video_has_hdr_signals(self):
        path = Path(__file__).parent / 'samples/extended/hdr10-test-pattern.mp4'
        raw = subprocess.check_output([
            'ffprobe', '-v', 'error', '-read_intervals', '%+#1', '-show_streams', '-show_frames', '-of', 'json', str(path),
        ], timeout=20)
        data = json.loads(raw)
        self.assertEqual(len(data['streams']), 1)
        stream = data['streams'][0]
        self.assertEqual((stream['codec_type'], stream['codec_name'], stream['pix_fmt']), ('video', 'av1', 'yuv420p10le'))
        self.assertEqual((stream['color_primaries'], stream['color_transfer'], stream['color_space']), ('bt2020', 'smpte2084', 'bt2020nc'))
        types = {entry['side_data_type'] for entry in data['frames'][0]['side_data_list']}
        self.assertTrue({'Mastering display metadata', 'Content light level metadata'}.issubset(types))


if __name__ == '__main__':
    unittest.main()
