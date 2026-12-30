"""Check related fictional HTML reports for preview and comparison."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent / 'samples/structure'


class ReportParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = Counter()
        self.attributes = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1
        self.attributes.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)


class HtmlFieldReportTests(unittest.TestCase):
    def test_both_reports_have_the_intended_structures(self):
        for state in ('before', 'after'):
            with self.subTest(state=state):
                text = (ROOT / f'field-report-{state}.html').read_text(encoding='utf-8')
                parser = ReportParser()
                parser.feed(text)
                self.assertEqual(parser.tags['table'], 1)
                self.assertEqual(parser.tags['svg'], 1)
                self.assertEqual(parser.tags['template'], 1)
                self.assertEqual(parser.tags['script'], 0)
                self.assertEqual(parser.tags['iframe'], 0)
                self.assertIn('محطة النهر', ''.join(parser.text))
                self.assertIn(('p', {'lang': 'ar', 'dir': 'rtl'}), parser.attributes)
                self.assertTrue(any(tag == 'th' and attrs.get('rowspan') == '2'
                                    for tag, attrs in parser.attributes))
                self.assertTrue(any(tag == 'th' and attrs.get('colspan') == '2'
                                    for tag, attrs in parser.attributes))
                self.assertTrue(any(tag == 'fieldset' and 'disabled' in attrs
                                    for tag, attrs in parser.attributes))
                for tag, attrs in parser.attributes:
                    self.assertFalse({'src', 'action', 'formaction', 'poster'} & attrs.keys(), tag)
                    if 'href' in attrs:
                        self.assertTrue(attrs['href'].startswith('#'))
                self.assertNotIn('url(', text.lower())
                self.assertNotIn('@import', text.lower())

    def test_later_report_changes_only_the_documented_fields(self):
        before = (ROOT / 'field-report-before.html').read_text(encoding='utf-8')
        after = (ROOT / 'field-report-after.html').read_text(encoding='utf-8')
        expected = before.replace('<td>10</td><td>Needs review</td>', '<td>12</td><td>Ready</td>')
        expected = expected.replace('<strong>Needs review</strong>', '<strong>Ready</strong>')
        expected = expected.replace('&gt;10&lt;/reading&gt;', '&gt;12&lt;/reading&gt;')
        expected = expected.replace('        <li>Check the seal.</li>\n',
                                    '        <li>Check the seal.</li>\n        <li>Record the final amount.</li>\n')
        self.assertEqual(after, expected)

    def test_link_only_partner_keeps_every_other_byte(self):
        before = (ROOT / 'field-report-before.html').read_bytes()
        after = (ROOT / 'field-report-link-changed.html').read_bytes()
        old = b'<a href="#readings">Readings</a>'
        new = b'<a href="#notes">Readings</a>'
        self.assertEqual(before.count(old), 1)
        self.assertEqual(after, before.replace(old, new))

    def test_hidden_content_partner_distinguishes_css_and_attribute(self):
        before = (ROOT / 'field-report-before.html').read_text(encoding='utf-8')
        hidden = (ROOT / 'field-report-hidden-content.html').read_text(encoding='utf-8')
        expected = before.replace('    .status {', '    .concealed { display: none; }\n    .status {')
        expected = expected.replace('    <section id="notes"><h2>Notes</h2>',
                                    '    <section id="notes"><h2>Notes</h2>\n'
                                    '      <p class="concealed">Cobalt lantern is a fictional draft.</p>\n'
                                    '      <p hidden>Amber orchard is a fictional draft.</p>')
        self.assertEqual(hidden, expected)

    def test_long_report_keeps_every_record_and_the_late_marker(self):
        text = (ROOT / 'long-html-late-marker.html').read_text(encoding='utf-8')
        lines = text.splitlines()
        self.assertEqual(lines[2], '<p>Blue box.</p>')
        self.assertEqual(lines[3:21003], [f'<p>Routine record {i:05d}.</p>' for i in range(1, 21001)])
        self.assertEqual(lines[21003], '<p>Cobalt lantern at the last line.</p>')
        self.assertEqual(lines[21004], '</body></html>')
        self.assertEqual(len(lines), 21005)


if __name__ == '__main__':
    unittest.main()
