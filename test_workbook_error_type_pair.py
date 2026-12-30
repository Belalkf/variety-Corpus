"""The two workbooks share visible text but store different cell types."""
from pathlib import Path
import unittest
from openpyxl import load_workbook
from zipfile import ZipFile


class WorkbookErrorTypeTests(unittest.TestCase):
    def test_error_and_literal_text_are_distinct(self):
        root = Path(__file__).parent / 'samples/workshop-documents'
        with ZipFile(root / 'workbook-result-error.xlsx') as before, ZipFile(root / 'workbook-result-text.xlsx') as after:
            self.assertEqual(before.namelist(), after.namelist())
            self.assertEqual([name for name in before.namelist() if before.read(name) != after.read(name)],
                             ['xl/worksheets/sheet1.xml'])
        for suffix, kind in (('error', 'e'), ('text', 's')):
            with self.subTest(kind=kind):
                book = load_workbook(root / f'workbook-result-{suffix}.xlsx', data_only=False)
                try:
                    cell = book['Results']['B2']
                    self.assertEqual(cell.value, '#DIV/0!')
                    self.assertEqual(cell.data_type, kind)
                    self.assertEqual(book['Results']['A2'].value, 'Pump')
                finally:
                    book.close()
