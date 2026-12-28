"""Check the fictional OCR fixture without requiring an OCR engine."""
from pathlib import Path
import unittest

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None


@unittest.skipUnless(PdfReader, 'Install pypdf to inspect the scanned PDF.')
class ScannedFixtureTests(unittest.TestCase):
    def test_two_image_only_pages_in_different_orientations(self):
        path = Path(__file__).parent / 'samples/documents-and-records/scanned-invoice-two-pages.pdf'
        pdf = PdfReader(path)
        self.assertEqual(len(pdf.pages), 2)
        self.assertTrue(all(not page.extract_text().strip() for page in pdf.pages))
        self.assertLess(pdf.pages[0].mediabox.width, pdf.pages[0].mediabox.height)
        self.assertGreater(pdf.pages[1].mediabox.width, pdf.pages[1].mediabox.height)
        for page in pdf.pages:
            objects = page['/Resources']['/XObject'].get_object()
            self.assertTrue(any(obj.get_object().get('/Subtype') == '/Image' for obj in objects.values()))
        self.assertNotIn('/Author', pdf.metadata)
        self.assertNotIn('/CreationDate', pdf.metadata)


if __name__ == '__main__':
    unittest.main()
