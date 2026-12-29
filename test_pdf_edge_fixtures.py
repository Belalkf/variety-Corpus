"""Check the synthetic malformed and mislabeled PDF input cases."""
from pathlib import Path
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


class PdfEdgeFixtureTests(unittest.TestCase):
    def test_incomplete_pdf_has_only_the_header_and_synthetic_text(self):
        root = Path(__file__).parent / 'samples/structure'
        self.assertEqual((root / 'truncated-header.pdf').read_bytes(),
                         b'%PDF-1.7\nSynthetic incomplete fixture\n')

    @unittest.skipUnless(Image, 'Install Pillow to inspect the image fixture.')
    def test_pdf_suffix_contains_png_without_metadata(self):
        path = Path(__file__).parent / 'samples/structure/png-with-pdf-suffix.pdf'
        with Image.open(path) as image:
            self.assertEqual((image.format, image.size), ('PNG', (2, 2)))
            self.assertEqual(image.info, {})


if __name__ == '__main__':
    unittest.main()
