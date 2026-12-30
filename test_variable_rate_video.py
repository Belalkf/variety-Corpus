"""Keep the controlled video timing case distinct from constant-rate clips."""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect video timing.')
class VariableRateVideoTests(unittest.TestCase):
    def test_silent_video_has_three_presentation_intervals(self):
        path = Path(__file__).parent / 'samples/extended/variable-frame-rate.mp4'
        raw = subprocess.check_output([
            'ffprobe', '-v', 'error', '-show_entries', 'stream=index,codec_type,time_base:packet=stream_index,pts',
            '-of', 'json', str(path),
        ], timeout=20)
        data = json.loads(raw)
        self.assertEqual([stream['codec_type'] for stream in data['streams']], ['video'])
        stream = data['streams'][0]
        base = Fraction(stream['time_base'])
        pts = sorted(int(packet['pts']) for packet in data['packets'] if packet['stream_index'] == stream['index'])
        intervals = Counter((b - a) * base for a, b in zip(pts, pts[1:]))
        self.assertEqual(len(pts), 315)
        self.assertEqual(intervals, {Fraction(1, 30): 90, Fraction(1, 15): 45, Fraction(1, 60): 179})


if __name__ == '__main__':
    unittest.main()
