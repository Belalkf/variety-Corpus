"""Keep the controlled display-matrix rotation case distinct from portrait pixels."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class RotatedVideoTests(unittest.TestCase):
    def test_video_has_rotation_and_mono_audio(self):
        path = Path(__file__).parent / 'samples/extended/rotated-90-test-pattern.mp4'
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)], timeout=20)
        streams = json.loads(raw)['streams']
        self.assertEqual([s['codec_type'] for s in streams], ['video', 'audio'])
        video, audio = streams
        self.assertEqual((video['width'], video['height']), (1280, 720))
        self.assertEqual([s['rotation'] for s in video['side_data_list'] if s['side_data_type'] == 'Display Matrix'], [-90])
        self.assertEqual((audio['codec_name'], audio['channels'], audio['sample_rate']), ('aac', 1, '48000'))


if __name__ == '__main__':
    unittest.main()
