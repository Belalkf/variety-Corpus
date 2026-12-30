"""Keep the deliberately incomplete JPEG distinct from a broken header."""
from pathlib import Path
import unittest

try:
    from PIL import Image, ImageFile
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow to inspect the photo.')
class TruncatedPhotoTests(unittest.TestCase):
    def test_header_is_readable_but_complete_decode_fails(self):
        path = Path(__file__).parent / 'samples/extended/truncated-photo.jpg'
        self.assertNotEqual(path.read_bytes()[-2:], b'\xff\xd9')
        previous = ImageFile.LOAD_TRUNCATED_IMAGES
        try:
            ImageFile.LOAD_TRUNCATED_IMAGES = False
            with Image.open(path) as image:
                self.assertEqual((image.format, image.size), ('JPEG', (640, 480)))
                with self.assertRaises(OSError):
                    image.load()
        finally:
            ImageFile.LOAD_TRUNCATED_IMAGES = previous


if __name__ == '__main__':
    unittest.main()
