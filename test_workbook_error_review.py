"""Keep the human review guide linked to the retained comparison pair."""
from pathlib import Path
import unittest


class WorkbookErrorReviewTests(unittest.TestCase):
    def test_links_and_required_checks(self):
        root = Path(__file__).parent / 'samples/workshop-documents'
        guide = (root / 'workbook-error-review.md').read_text(encoding='utf-8')
        for name in ('workbook-result-error.xlsx', 'workbook-result-text.xlsx'):
            self.assertTrue((root/name).is_file())
            self.assertIn(f']({name})', guide)
        for phrase in ('Results B2', '#DIV/0!', 'not retained', 'source-worker'):
            self.assertIn(phrase.casefold(), guide.casefold())


if __name__ == '__main__':
    unittest.main()
