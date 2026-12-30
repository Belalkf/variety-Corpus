"""Keep the image useful for ICC profile and print-density checks."""
from io import BytesIO
from pathlib import Path
import unittest

try:
    from PIL import Image, ImageCms
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow with ImageCms to inspect the fixture.')
class SrgbFieldChartTests(unittest.TestCase):
    def test_srgb_profile_and_density(self):
        path = Path(__file__).parent / 'samples/extended/srgb-field-chart.jpg'
        with Image.open(path) as image:
            self.assertEqual((image.format, image.mode, image.size), ('JPEG', 'RGB', (960, 600)))
            self.assertEqual(image.info['dpi'], (300, 300))
            profile = ImageCms.ImageCmsProfile(BytesIO(image.info['icc_profile']))
            self.assertIn('sRGB', ImageCms.getProfileName(profile))
            self.assertIn('No copyright, use freely', ImageCms.getProfileCopyright(profile))
            self.assertFalse(image.getexif())


if __name__ == '__main__':
    unittest.main()
