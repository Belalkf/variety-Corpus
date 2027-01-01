"""Keep the GIF timing pair different in one delay byte only."""
from pathlib import Path
import unittest
from PIL import Image, ImageChops


class GifTimingPairTest(unittest.TestCase):
    def test_second_frame_delay_changes_without_pixels_or_disposal(self):
        root = Path(__file__).parent / 'samples/extended'
        before, after = root / 'moving-marker.gif', root / 'moving-marker-timing-changed.gif'
        left, right = before.read_bytes(), after.read_bytes()
        self.assertEqual(len(left), len(right))
        self.assertEqual([(a, b) for a, b in zip(left, right) if a != b], [(24, 90)])
        with Image.open(before) as one, Image.open(after) as two:
            self.assertEqual((one.n_frames, two.n_frames), (2, 2))
            for i, times in enumerate(((120, 120), (240, 900))):
                one.seek(i); two.seek(i)
                self.assertEqual((one.info['duration'], two.info['duration']), times)
                self.assertEqual(one.disposal_method, two.disposal_method)
                self.assertIsNone(ImageChops.difference(one.convert('RGBA'), two.convert('RGBA')).getbbox(alpha_only=False))


if __name__ == '__main__':
    unittest.main()
