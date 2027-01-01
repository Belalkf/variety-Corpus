"""Keep the fictional report useful for testing copy fidelity."""
from pathlib import Path
import unittest

ROOT = Path(__file__).parent / 'samples/documents-and-records'


class ReportCopyFidelityTests(unittest.TestCase):
    def test_source_has_the_exact_reviewed_cases(self):
        raw = (ROOT / 'report-copy-fidelity.txt').read_bytes()
        text = raw.decode('utf-8')
        lines = text.splitlines()
        self.assertIn('Price  42 EUR', lines)
        self.assertIn('  Pickup: west desk', lines)
        self.assertIn('Formula: a × b ≠ c', lines)
        self.assertIn('Symbol: A 𝄞 B', lines)
        self.assertIn('Deutsch: Grüße aus Köln.', lines)
        self.assertIn('العربية: الموعد يوم الجمعة.', lines)
        self.assertTrue(raw.endswith(b'\n'))

    def test_guide_points_to_source_and_both_formats(self):
        guide = (ROOT / 'report-copy-fidelity-review.md').read_text(encoding='utf-8')
        self.assertIn('(report-copy-fidelity.txt)', guide)
        self.assertIn('Markdown', guide)
        self.assertIn('PDF', guide)


if __name__ == '__main__':
    unittest.main()
