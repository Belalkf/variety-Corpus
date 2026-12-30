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


class GroupedCountsTests(unittest.TestCase):
    def test_grouped_counts_are_not_prices(self):
        root = Path(__file__).parent / 'samples/documents-and-records'
        text = (root / 'grouped-counts.txt').read_text(encoding='utf-8')
        for count in ('1 250 orders', '2\u00a0400 orders', '3\u202f750 orders', '1 250 000 orders'):
            self.assertIn(count, text)
        self.assertNotIn('€', text)


if __name__ == '__main__':
    unittest.main()
