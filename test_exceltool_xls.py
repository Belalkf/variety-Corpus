"""Check the retained legacy workbook with independently installed readers."""
from pathlib import Path
import struct
import unittest

try:
    import olefile
    from python_calamine import CalamineWorkbook
except ImportError:
    olefile = CalamineWorkbook = None


@unittest.skipUnless(olefile and CalamineWorkbook, 'Install olefile and python-calamine to inspect the XLS fixture.')
class ExceltoolXlsTests(unittest.TestCase):
    def test_sheets_values_and_no_formula_records(self):
        path = Path(__file__).parent / 'samples/workshop-documents/exceltool-sales-orders.xls'
        with CalamineWorkbook.from_path(str(path)) as book:
            self.assertEqual(book.sheet_names, ['Orders', 'About'])
            rows = book.get_sheet_by_name('Orders').to_python(skip_empty_area=False)
            self.assertEqual(len(rows), 251)
            self.assertEqual(rows[0][0], 'Order ID')
            self.assertEqual(rows[1][0], 'SO-10001')
            self.assertAlmostEqual(rows[1][8] * rows[1][9], rows[1][10])
        with olefile.OleFileIO(str(path), raise_defects=olefile.DEFECT_INCORRECT) as ole:
            self.assertEqual(ole.listdir(), [['\x01Sh33tJ5'], ['\x05DocumentSummaryInformation'],
                                             ['\x05SummaryInformation'], ['Workbook']])
            data = ole.openstream('Workbook').read()
        offset = 0
        formulas = 0
        while offset < len(data):
            self.assertLessEqual(offset + 4, len(data))
            kind, length = struct.unpack_from('<HH', data, offset)
            offset += 4
            self.assertLessEqual(offset + length, len(data))
            formulas += kind in {0x0006, 0x0206, 0x0406}
            offset += length
        self.assertEqual(formulas, 0)


if __name__ == '__main__':
    unittest.main()
