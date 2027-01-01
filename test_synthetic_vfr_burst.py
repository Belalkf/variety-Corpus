"""Check a low-average-rate clip with a short fast frame burst."""
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect the video.')
class FastBurstTests(unittest.TestCase):
    def test_low_average_does_not_hide_fast_intervals(self):
        path = Path(__file__).parent / 'samples/extended/synthetic-vfr-burst.mp4'
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
            '-show_entries', 'stream=avg_frame_rate:frame=best_effort_timestamp_time',
            '-of', 'json', str(path)], timeout=20)
        result = json.loads(raw)
        self.assertLess(Fraction(result['streams'][0]['avg_frame_rate']), 60)
        times = [float(f['best_effort_timestamp_time']) for f in result['frames']]
        self.assertEqual(len(times), 38)
        gaps = [b - a for a, b in zip(times, times[1:])]
        self.assertLess(min(gaps), .003)
        self.assertGreater(max(gaps), .09)


if __name__ == '__main__':
    unittest.main()
