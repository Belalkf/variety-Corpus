"""The fictional orientation pair has matching displayed pixels, not matching files."""
from pathlib import Path
import unittest
from PIL import Image, ImageChops, ImageOps


class OrientationPairTest(unittest.TestCase):
    def test_partner_has_oriented_pixels_and_no_exif(self):
        root = Path(__file__).parent / 'samples/structure'
        before, after = root / 'rotated-exif.jpg', root / 'rotated-exif-normalized.png'
        self.assertNotEqual(before.read_bytes(), after.read_bytes())
        with Image.open(before) as original, Image.open(after) as normalized:
            self.assertEqual(original.size, (160, 96))
            self.assertEqual(original.getexif().get(274), 6)
            self.assertEqual(normalized.size, (96, 160))
            self.assertFalse(normalized.getexif())
            self.assertFalse(normalized.info)
            self.assertIsNone(ImageChops.difference(ImageOps.exif_transpose(original).convert('RGB'), normalized.convert('RGB')).getbbox())


if __name__ == '__main__':
    unittest.main()
