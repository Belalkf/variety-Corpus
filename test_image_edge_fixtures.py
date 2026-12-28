"""Check image fixtures that exercise file type and failure handling."""
from pathlib import Path
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow to inspect the image fixtures.')
class ImageEdgeFixtureTests(unittest.TestCase):
    def test_jpeg_with_png_suffix_and_truncated_png(self):
        root = Path(__file__).parent / 'samples/structure'
        wrong = root / 'jpeg-with-png-suffix.png'
        self.assertEqual(wrong.read_bytes(), (root / 'rotated-exif.jpg').read_bytes())
        with Image.open(wrong) as image:
            self.assertEqual(image.format, 'JPEG')
        broken = root / 'truncated-header.png'
        self.assertEqual(broken.read_bytes(), (root / 'indexed-alpha.png').read_bytes()[:20])
        with self.assertRaises((OSError, ValueError)):
            Image.open(broken)


if __name__ == '__main__':
    unittest.main()
