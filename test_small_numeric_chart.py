"""Keep the fictional chart's blank controls and review guide usable."""
from pathlib import Path
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


@unittest.skipUnless(Image, 'Install Pillow to inspect image fixtures.')
class SmallNumericChartTests(unittest.TestCase):
    def test_cells_and_review_guide(self):
        root = Path(__file__).parent / 'samples/extended'
        guide = (root / 'small-numeric-chart-review.md').read_text(encoding='utf-8')
        self.assertIn('| Run 1 | 12.04 | 12.40 | blank | 0.08 |', guide)
        self.assertIn('| Run 2 | 5.60 | blank | 5.06 | -0.8 |', guide)
        self.assertIn('| Run 3 | blank | 102 | 10.2 | 0.00 |', guide)
        with Image.open(root / 'small-numeric-chart.png') as image:
            self.assertEqual((image.format, image.mode, image.size), ('PNG', 'RGB', (760, 420)))
            self.assertFalse(image.info)
            blanks = {(0, 2), (1, 1), (2, 0)}
            for row in range(3):
                for column in range(4):
                    x, y = 95 + column * 145, 140 + row * 70
                    with image.crop((x + 8, y + 6, x + 112, y + 49)) as cell:
                        colors = cell.getcolors(maxcolors=10000)
                        self.assertIsNotNone(colors)
                        self.assertEqual(len(colors) == 1, (row, column) in blanks)
