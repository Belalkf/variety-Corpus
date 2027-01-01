"""Keep the fictional German translation slide safe and structurally useful."""
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile


class GermanReportReviewTests(unittest.TestCase):
    def test_slide_note_link_formatting_and_metadata(self):
        path = Path(__file__).parent / 'samples/workshop-documents/german-report-review.pptx'
        with ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            names = archive.namelist()
            self.assertFalse(archive.comment)
            self.assertTrue(all(entry.date_time == (2026, 1, 1, 0, 0, 0)
                                and not entry.comment and not entry.extra
                                for entry in archive.infolist()))
            self.assertFalse(any(name.lower().endswith(('.bin', '.jpeg', '.jpg', '.png')) for name in names))
            self.assertFalse(any('embedding' in name.lower() or 'activex' in name.lower() for name in names))
            slide = ET.fromstring(archive.read('ppt/slides/slide1.xml'))
            texts = [node.text for node in slide.iter() if node.tag.endswith('}t') and node.text]
            self.assertEqual(texts, ['Projektbericht', 'Das kleine Haus ', 'hat zwei blaue Türen.', 'Status', 'Bereit zur Prüfung', 'Weitere Informationen'])
            properties = [node.attrib for node in slide.iter() if node.tag.endswith('}rPr')]
            self.assertTrue(any(item.get('b') == '1' for item in properties))
            self.assertTrue(any(item.get('i') == '1' for item in properties))
            notes = ET.fromstring(archive.read('ppt/notesSlides/notesSlide1.xml'))
            self.assertIn('Fictional speaker note; leave unchanged.', [n.text for n in notes.iter()])
            external = []
            for name in names:
                if name.endswith('.rels'):
                    external.extend(item.get('Target') for item in ET.fromstring(archive.read(name)) if item.get('TargetMode') == 'External')
            self.assertEqual(external, ['https://example.invalid/info'])
            core = archive.read('docProps/core.xml').decode('utf-8')
            self.assertNotIn('balkufri', core.lower())
            self.assertNotIn('Steve Canny', core)
            self.assertIn('Fictional German project report', core)


if __name__ == '__main__':
    unittest.main()
