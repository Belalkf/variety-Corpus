"""Keep the fictional fee amounts and their Unicode grouping separators."""
from pathlib import Path
import unittest


class GroupedFeesTests(unittest.TestCase):
    def test_exact_fees_and_review_link(self):
        root = Path(__file__).parent / 'samples/documents-and-records'
        text = (root / 'grouped-fees.txt').read_text(encoding='utf-8')
        for amount in ('1 250,50 €', '2\u00a0400,00 €', '3\u202f750,25 €'):
            self.assertIn(amount, text)
        self.assertIn('](grouped-fees.txt)', (root / 'grouped-fees-review.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
