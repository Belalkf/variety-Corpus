"""Keep the image useful for alpha preservation and refusal checks."""
from pathlib import Path
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow to inspect image fixtures.')
class TransparentDashboardTests(unittest.TestCase):
    def test_alpha_includes_clear_partial_and_opaque_pixels(self):
        path = Path(__file__).parent / 'samples/structure/transparent-dashboard.png'
        with Image.open(path) as image:
            self.assertEqual((image.format, image.mode, image.size), ('PNG', 'RGBA', (960, 600)))
            alpha = image.getchannel('A')
            values = {value for _, value in alpha.getcolors()}
            self.assertTrue({0, 80, 190, 228, 255}.issubset(values))
            self.assertEqual(image.info, {})


if __name__ == '__main__':
    unittest.main()
