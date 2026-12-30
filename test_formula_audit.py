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
        self.assertEqual(len(cells), 7)
        self.assertEqual(set(cells), {(1, 3), (1, 4), (2, 3), (2, 4), (3, 3), (4, 3), (5, 3)})


class FormulaAuditChangeTests(unittest.TestCase):
    def test_only_one_formula_changes(self):
        from zipfile import ZipFile
        before = ROOT/'fictional-formula-audit.xlsx'
        after = ROOT/'fictional-formula-audit-changed.xlsx'
        member = 'xl/worksheets/sheet1.xml'
        old = b"<f>D4*'Rates'!$B$2</f>"
        new = b"<f>D4*'Rates'!$B$2*2</f>"
        with ZipFile(before) as a, ZipFile(after) as b:
            self.assertEqual(a.namelist(), b.namelist())
            self.assertEqual([name for name in a.namelist() if a.read(name) != b.read(name)], [member])
            self.assertEqual(a.read(member).count(old), 1)
            self.assertEqual(a.read(member).replace(old, new), b.read(member))


class FormulaCacheKindTests(unittest.TestCase):
    @unittest.skipUnless(load_workbook, 'Install openpyxl to inspect cached values.')
    def test_only_stored_cache_type_differs(self):
        from zipfile import ZipFile
        before = ROOT/'fictional-formula-cache-error.xlsx'
        after = ROOT/'fictional-formula-cache-text.xlsx'
        member = 'xl/worksheets/sheet1.xml'
        with ZipFile(before) as a, ZipFile(after) as b:
            self.assertEqual(a.namelist(), b.namelist())
            self.assertEqual([name for name in a.namelist() if a.read(name) != b.read(name)], [member])
            old = b'<c r="D6" t="e"><f>1/0</f><v>#DIV/0!</v></c>'
            new = b'<c r="D6" t="str"><f>1/0</f><v>#DIV/0!</v></c>'
            self.assertEqual(a.read(member).count(old), 1)
            self.assertEqual(a.read(member).replace(old, new), b.read(member))
        for path, kind in ((before, 'e'), (after, 's')):
            for values_only, expected, expected_kind in ((False, '=1/0', 'f'), (True, '#DIV/0!', kind)):
                book = load_workbook(path, read_only=True, data_only=values_only)
                try:
                    cell = book['Orders']['D6']
                    self.assertEqual((cell.value, cell.data_type), (expected, expected_kind))
                finally:
                    book.close()


if __name__ == '__main__':
    unittest.main()
