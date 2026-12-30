"""Check the fictional XLS contains the intended BIFF formula records."""
from pathlib import Path
import struct
import unittest
try:
    import olefile
except ImportError:
    olefile = None


@unittest.skipUnless(olefile, 'Install olefile to inspect the XLS container.')
class WorkshopLegacyXlsTests(unittest.TestCase):
    def test_formula_record_cells(self):
        path = Path(__file__).parent / 'samples/workshop-documents/order-chart-rich.xls'
        with olefile.OleFileIO(str(path)) as document:
            data = document.openstream('Workbook').read()
        offset, cells = 0, []
        while offset + 4 <= len(data):
            record, size = struct.unpack_from('<HH', data, offset)
            self.assertLessEqual(offset + 4 + size, len(data))
            if record in (0x0006, 0x0206, 0x0406):
                cells.append(struct.unpack_from('<HH', data, offset + 4))
            offset += 4 + size
        self.assertEqual(offset, len(data))
        self.assertEqual(cells, [(1, 2), (2, 2)])


if __name__ == '__main__':
    unittest.main()
