"""Check line folding and content in the fictional vCard 4 sample."""
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parent / 'samples/extended/fictional-contacts-v4.vcf'


class VcardFixtureTests(unittest.TestCase):
    def test_two_cards_use_utf8_crlf_and_folded_lines(self):
        raw = PATH.read_bytes()
        self.assertNotIn(b'\n', raw.replace(b'\r\n', b''))
        lines = raw.split(b'\r\n')
        self.assertTrue(any(line.startswith(b' ') for line in lines))
        for line in lines:
            self.assertLessEqual(len(line), 75)
            line.decode('utf-8')
        text = raw.replace(b'\r\n ', b'').decode('utf-8')
        self.assertEqual(text.count('BEGIN:VCARD\r\nVERSION:4.0\r\n'), 2)
        self.assertEqual(text.count('END:VCARD\r\n'), 2)
        self.assertIn('FN:وحدة اختبار\r\n', text)
        self.assertIn('EMAIL;TYPE=work;PREF=1:one@example.invalid\r\n', text)
        self.assertIn('EMAIL;TYPE=home:alternate@example.invalid\r\n', text)
        self.assertIn(r'ADR;TYPE=work:;;Unit 7\, Example Walk;Testville;;00000;Example', text)
        self.assertIn(r'NOTE:First line\nSecond line\,', text)
        self.assertIn('محطة النهر محطة النهر محطة النهر.', text)


if __name__ == '__main__':
    unittest.main()
