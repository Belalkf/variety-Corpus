"""Check a synthetic high-speed variable-frame-rate input."""
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class FastVariableRateTests(unittest.TestCase):
    def test_short_and_long_frame_intervals(self):
        path = Path(__file__).parent / 'samples/extended/synthetic-fast-vfr.mp4'
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
            '-show_entries', 'stream=avg_frame_rate:frame=best_effort_timestamp_time',
            '-of', 'json', str(path)], timeout=20)
        result = json.loads(raw)
        self.assertGreater(Fraction(result['streams'][0]['avg_frame_rate']), 200)
        times = [float(f['best_effort_timestamp_time']) for f in result['frames']]
        self.assertEqual(len(times), 360)
        self.assertEqual({round(b - a, 5) for a, b in zip(times, times[1:])}, {.00208, .00625})


if __name__ == '__main__':
    unittest.main()
