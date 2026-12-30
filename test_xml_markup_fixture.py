"""Keep the XML markup-only comparison case reproducible."""

from pathlib import Path
import unittest
from xml.etree import ElementTree as ET


class XmlMarkupFixtureTests(unittest.TestCase):
    def test_only_comment_and_processing_instruction_change(self):
        root = Path(__file__).parent / 'samples/structure'
        before = (root / 'field-readings.xml').read_bytes()
        after = (root / 'field-readings-markup-changed.xml').read_bytes()
        old_pi, new_pi = b'kind="fictional-report"', b'kind="revised-report"'
        old_comment = b'Fictional content, for local tests.'
        new_comment = b'Review this source before publishing.'
        self.assertEqual(before.count(old_pi), 1)
        self.assertEqual(before.count(old_comment), 1)
        self.assertEqual(before.replace(old_pi, new_pi).replace(old_comment, new_comment), after)
        self.assertEqual(ET.tostring(ET.fromstring(before)), ET.tostring(ET.fromstring(after)))


if __name__ == '__main__':
    unittest.main()
