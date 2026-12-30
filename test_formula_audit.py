"""Keep the source formulas and the Excel 97 formula records distinct."""
from pathlib import Path
import struct
import unittest
try:
    import olefile
except ImportError:
    olefile = None
try:
    from openpyxl import load_workbook
except ImportError:
    load_workbook = None

ROOT = Path(__file__).parent / 'samples/workshop-documents'


class FormulaAuditTests(unittest.TestCase):
    @unittest.skipUnless(load_workbook, 'Install openpyxl to inspect the XLSX source.')
    def test_xlsx_formulas_and_literal_error(self):
        book = load_workbook(ROOT/'fictional-formula-audit.xlsx', read_only=True, data_only=False)
        try:
            sheet = book['Orders']
            self.assertEqual(sheet['D6'].value, '=1/0')
            self.assertEqual((sheet['E6'].value, sheet['E6'].data_type), ('#DIV/0!', 's'))
            self.assertEqual(book['Rates']['B3'].value, '0042')
            self.assertEqual(sum(cell.data_type == 'f' for row in sheet for cell in row), 7)
        finally:
            book.close()

    @unittest.skipUnless(olefile, 'Install olefile to inspect the XLS container.')
    def test_xls_has_seven_formula_records(self):
        with olefile.OleFileIO(str(ROOT/'fictional-formula-audit.xls')) as book:
            data = book.openstream('Workbook').read()
        offset, cells = 0, []
        while offset + 4 <= len(data):
            kind, length = struct.unpack_from('<HH', data, offset)
            self.assertLessEqual(offset + 4 + length, len(data))
            if kind in (0x0006, 0x0206, 0x0406):
                cells.append(struct.unpack_from('<HH', data, offset + 4))
            offset += 4 + length
        self.assertEqual(offset, len(data))
        self.assertEqual(set(cells), {(1, 3), (1, 4), (2, 3), (2, 4), (3, 3), (4, 3), (5, 3)})


if __name__ == '__main__':
    unittest.main()
