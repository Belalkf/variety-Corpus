"""Check related XML documents without losing namespace distinctions."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent / 'samples/structure'
MEASURE = '{urn:variety:measure}'
REPORT = '{urn:variety:report}'


def tree(element):
    return (element.tag, sorted(element.attrib.items()), element.text, element.tail,
            [tree(child) for child in element])


class XmlFieldReadingsTests(unittest.TestCase):
    def test_namespace_prefixes_do_not_change_expanded_tree(self):
        source = (ROOT / 'field-readings.xml').read_text(encoding='utf-8')
        alternate = (ROOT / 'field-readings-prefix.xml').read_text(encoding='utf-8')
        self.assertNotEqual(source, alternate)
        self.assertEqual(tree(ET.fromstring(source)), tree(ET.fromstring(alternate)))
        self.assertIn('<![CDATA[1 < 2 & 3 > 2]]>', source)
        self.assertIn('<?fixture kind="fictional-report"?>', source)
        self.assertNotIn('<!DOCTYPE', source)

    def test_changed_state_alters_only_one_reading(self):
        original = ET.parse(ROOT / 'field-readings.xml').getroot()
        changed = ET.parse(ROOT / 'field-readings-changed.xml').getroot()
        values = changed.findall('.//' + MEASURE + 'value')
        self.assertEqual([item.text for item in values], ['13', '8'])
        self.assertEqual(changed.find(REPORT + 'expression').text, '1 < 2 & 3 > 2')
        note = changed.find(REPORT + 'note')
        self.assertEqual((note.text, note[0].text, note[0].tail), ('Keep ', 'all', ' values & units together.'))
        values[0].text = '12'
        self.assertEqual(tree(original), tree(changed))


if __name__ == '__main__':
    unittest.main()
