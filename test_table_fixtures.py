"""Check the synthetic table structures and their declared rights."""
import csv
from pathlib import Path
import unittest


class TableFixtureTests(unittest.TestCase):
    def test_long_tables_keep_all_rows(self):
        root = Path(__file__).resolve().parent / 'samples/documents-and-records'
        for suffix, delimiter in (('csv', ','), ('tsv', '\t')):
            with self.subTest(suffix=suffix), (root / f'table-1001.{suffix}').open(newline='') as stream:
                rows = list(csv.reader(stream, delimiter=delimiter))
            self.assertEqual(len(rows), 1002)
            self.assertEqual(rows[0], ['id', 'note'])
            self.assertEqual(rows[-1], ['1001', 'sample 1001'])

    def test_formula_example_is_fictional(self):
        root = Path(__file__).resolve().parent
        with (root / 'samples/documents-and-records/formula-like-cell.csv').open(newline='') as stream:
            rows = list(csv.reader(stream))
        self.assertEqual(rows, [['id', 'formula'], ['1', '=1+2'], ['2', 'plain']])
        self.assertIn('CC0 1.0', (root / 'notices/table-synthetic-cc0.md').read_text())

    def test_formula_prefix_variants_keep_controls_and_unicode(self):
        path = Path(__file__).parent / 'samples/documents-and-records/formula-prefix-variants.csv'
        with path.open(encoding='utf-8', newline='') as stream:
            rows = dict(list(csv.reader(stream))[1:])
        self.assertEqual(len(rows), 16)
        self.assertEqual(rows['leading-space'], ' =1+2')
        self.assertEqual(rows['leading-tab'], '\t=1+2')
        self.assertEqual(rows['leading-cr'], '\r=1+2')
        self.assertEqual(rows['leading-lf'], '\n=1+2')
        self.assertEqual(rows['leading-bom'], '\ufeff=1+2')
        self.assertEqual(rows['fullwidth-equals'], '＝1+2')
        self.assertEqual(rows['literal-apostrophe'], "'=1+2")
        self.assertEqual(rows['quoted-punctuation'], 'safe,"quoted",=1+2')
        self.assertEqual(rows['leading-zero-id'], '0042')
