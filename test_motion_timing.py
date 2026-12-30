"""Confirm that this pair changes timing, not frames or other bytes."""
from pathlib import Path
import unittest

try:
    from PIL import Image, ImageChops
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow to inspect image fixtures.')
class MotionTimingTests(unittest.TestCase):
    def test_only_second_duration_changes(self):
        root = Path(__file__).parent / 'samples/extended'
        before, after = root / 'motion-bars.webp', root / 'motion-bars-timing-changed.webp'
        a, b = before.read_bytes(), after.read_bytes()
        self.assertEqual(len(a), len(b))
        self.assertEqual([i for i, (x, y) in enumerate(zip(a, b)) if x != y], [202, 203])
        with Image.open(before) as first, Image.open(after) as second:
            self.assertEqual(first.n_frames, 2)
            self.assertEqual(second.n_frames, 2)
            durations = [[], []]
            for i in range(2):
                first.seek(i); second.seek(i)
                first.load(); second.load()
                durations[0].append(first.info['duration'])
                durations[1].append(second.info['duration'])
                with ImageChops.difference(first.convert('RGBA'), second.convert('RGBA')) as diff:
                    self.assertIsNone(diff.getbbox(alpha_only=False))
            self.assertEqual(durations, [[125, 350], [125, 1250]])


    def test_only_animation_loop_count_changes(self):
        root = Path(__file__).parent / 'samples/extended'
        before, after = root / 'motion-bars.webp', root / 'motion-bars-loop-changed.webp'
        a, b = before.read_bytes(), after.read_bytes()
        self.assertEqual(len(a), len(b))
        self.assertEqual([i for i, (x, y) in enumerate(zip(a, b)) if x != y], [42])
        with Image.open(before) as first, Image.open(after) as second:
            self.assertEqual((first.info['loop'], second.info['loop']), (1, 0))
            self.assertEqual((first.n_frames, second.n_frames), (2, 2))
            for i in range(2):
                first.seek(i); second.seek(i)
                first.load(); second.load()
                self.assertEqual(first.info['duration'], second.info['duration'])
                with ImageChops.difference(first.convert('RGBA'), second.convert('RGBA')) as diff:
                    self.assertIsNone(diff.getbbox(alpha_only=False))


if __name__ == '__main__':
    unittest.main()
