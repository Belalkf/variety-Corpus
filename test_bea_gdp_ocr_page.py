"""Check the retained public-data page image and its scoped review guide."""
from pathlib import Path
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow to inspect image fixtures.')
class BeaGdpOcrPageTests(unittest.TestCase):
    def test_page_and_reference_values(self):
        root = Path(__file__).parent / 'samples/extended'
        guide = (root / 'bea-gdp-2019-table-review.md').read_text(encoding='utf-8')
        for row in ('| 1 | Gross domestic product (GDP) | 3.1 |',
                    '| 2 | Personal consumption expenditures | 0.9 |',
                    '| 4 | Durable goods | -2.4 |',
                    '| 5 | Nondurable goods | 2.3 |',
                    '| 7 | Gross private domestic investment | 6.0 |'):
            self.assertIn(row, guide)
        with Image.open(root / 'bea-gdp-2019-table-page.png') as image:
            self.assertEqual((image.format, image.mode, image.size), ('PNG', 'RGB', (850, 1100)))
            self.assertEqual(set(image.info), {'dpi'})
            self.assertAlmostEqual(image.info['dpi'][0], 100, places=1)
