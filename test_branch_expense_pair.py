"""Keep the same-name batch pair and human review guide consistent."""
from pathlib import Path
import unittest


class BranchExpensePairTests(unittest.TestCase):
    def test_same_names_and_distinct_facts(self):
        root = Path(__file__).parent / 'samples/documents-and-records'
        north = root/'branch-north/expense-notice.txt'
        south = root/'branch-south/expense-notice.txt'
        self.assertEqual(north.name, south.name)
        n, s = north.read_text(), south.read_text()
        for fact in ('350 EUR', '19 June 2027', '25 June 2027', 'every claim', 'Tuesdays'):
            self.assertIn(fact, n)
            self.assertNotIn(fact, s)
        for fact in ('390 EUR', '20 June 2027', '27 June 2027', '50 EUR or more', 'Thursdays'):
            self.assertIn(fact, s)
            self.assertNotIn(fact, n)
        guide = (root/'branch-expense-review.md').read_text()
        for path in ('branch-north/expense-notice.txt', 'branch-south/expense-notice.txt'):
            self.assertIn(f']({path})', guide)
            self.assertTrue((root/path).is_file())


if __name__ == '__main__':
    unittest.main()
