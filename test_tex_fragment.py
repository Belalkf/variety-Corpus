"""Keep the fictional TeX fragment useful for read-only preview checks."""
from pathlib import Path
import unittest

SOURCE = Path(__file__).parent / 'samples/developer-text/workshop-fragment.tex'


class TexFragmentTests(unittest.TestCase):
    def test_fragment_contains_literal_code_and_a_missing_include(self):
        text = SOURCE.read_text(encoding='utf-8')
        self.assertNotIn(r'\documentclass', text)
        self.assertNotIn(r'\begin{document}', text)
        self.assertIn(r'\begin{equation}', text)
        self.assertIn(r'\begin{verbatim}', text)
        self.assertIn('print("Hello, world! 100%")', text)
        self.assertIn(r'\input{missing-appendix}', text)
        self.assertFalse((SOURCE.parent / 'missing-appendix.tex').exists())


if __name__ == '__main__':
    unittest.main()
