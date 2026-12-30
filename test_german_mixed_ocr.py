"""Check that the mixed OCR fixture separates selectable and image text."""
from pathlib import Path
import unittest

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None


@unittest.skipUnless(PdfReader, 'Install pypdf to inspect the mixed OCR fixture.')
class GermanMixedOcrTests(unittest.TestCase):
    def test_selectable_first_page_and_german_image_second_page(self):
        path = Path(__file__).parent / 'samples/documents-and-records/german-mixed-ocr.pdf'
        pdf = PdfReader(path)
        self.assertEqual(len(pdf.pages), 2)
        self.assertEqual(pdf.pages[0].extract_text().strip(), 'Selectable cover page 1')
        self.assertEqual(pdf.pages[1].extract_text().strip(), '')
        images = [item.get_object() for item in pdf.pages[1]['/Resources']['/XObject'].get_object().values()]
        self.assertEqual(len(images), 1)
        self.assertEqual((images[0]['/Subtype'], images[0]['/Width'], images[0]['/Height']), ('/Image', 1200, 600))
        self.assertEqual(len(images[0].get_data()), 1200 * 600)
        self.assertNotIn('/Author', pdf.metadata)
        self.assertNotIn('/CreationDate', pdf.metadata)


if __name__ == '__main__':
    unittest.main()
