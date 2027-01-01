"""Keep the natural silent SDR video useful for timing and compression checks."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest

SOURCE = Path(__file__).parent / 'samples/extended/usgs-sacramento-boat.mp4'


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class UsgsBoatTests(unittest.TestCase):
    def test_video_stream_and_packet_timing(self):
        data = json.loads(subprocess.check_output([
            'ffprobe', '-v', 'error', '-show_streams', '-show_chapters',
            '-show_packets', '-show_entries',
            'stream=codec_type,codec_name,width,height,avg_frame_rate:chapter=id:packet=pts_time',
            '-of', 'json', str(SOURCE)], timeout=30))
        self.assertEqual([(s['codec_type'], s['codec_name'], s['width'], s['height'], s['avg_frame_rate'])
                          for s in data['streams']], [('video', 'h264', 1280, 720, '30/1')])
        self.assertEqual(data['chapters'], [])
        stamps = [float(p['pts_time']) for p in data['packets']]
        self.assertEqual(len(stamps), 552)
        self.assertTrue(all(abs(stamp - index / 30) < .000001 for index, stamp in enumerate(stamps)))


if __name__ == '__main__':
    unittest.main()
