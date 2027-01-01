"""Check the synthetic high-frame-rate test video."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class HighFrameRateTests(unittest.TestCase):
    def test_silent_video_has_180_frames_at_120_fps(self):
        path = Path(__file__).parent / 'samples/extended/synthetic-120fps.mp4'
        raw = subprocess.check_output([
            'ffprobe', '-v', 'error', '-count_frames', '-show_entries',
            'stream=codec_type,width,height,avg_frame_rate,nb_read_frames',
            '-of', 'json', str(path),
        ], timeout=20)
        streams = json.loads(raw)['streams']
        self.assertEqual(len(streams), 1)
        self.assertEqual(streams[0]['codec_type'], 'video')
        self.assertEqual((streams[0]['width'], streams[0]['height']), (320, 180))
        self.assertEqual(streams[0]['avg_frame_rate'], '120/1')
        self.assertEqual(streams[0]['nb_read_frames'], '180')


if __name__ == '__main__':
    unittest.main()
