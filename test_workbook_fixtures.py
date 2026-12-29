"""Check workbook structures without expanding the repeated ODS grid."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent / 'samples/documents-and-records'
SHEET = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
TABLE = '{urn:oasis:names:tc:opendocument:xmlns:table:1.0}'


class WorkbookFixtureTests(unittest.TestCase):
    def test_packages_have_only_expected_parts_and_generic_authors(self):
        parts = {'docProps/app.xml', 'docProps/core.xml', 'xl/theme/theme1.xml',
                 'xl/worksheets/sheet1.xml', 'xl/styles.xml', '_rels/.rels',
                 'xl/workbook.xml', 'xl/_rels/workbook.xml.rels', '[Content_Types].xml'}
        for name in ('sparse-range.xlsx', 'large-text-export.xlsx', 'large-record-export.xlsx'):
            with self.subTest(name=name), ZipFile(ROOT / name) as package:
                self.assertEqual(set(package.namelist()), parts)
                core = ET.fromstring(package.read('docProps/core.xml'))
                creator = core.find('{http://purl.org/dc/elements/1.1/}creator')
                self.assertIn(creator.text, {'openpyxl', 'Treaner synthetic corpus'})
                for part in ('_rels/.rels', 'xl/_rels/workbook.xml.rels'):
                    links = ET.fromstring(package.read(part))
                    self.assertFalse(any(link.get('TargetMode') == 'External' for link in links))
        with ZipFile(ROOT / 'repeated-populated.ods') as package:
            self.assertEqual(set(package.namelist()),
                             {'mimetype', 'styles.xml', 'content.xml', 'meta.xml', 'META-INF/manifest.xml'})

    def test_sparse_workbook_has_two_stored_cells(self):
        with ZipFile(ROOT / 'sparse-range.xlsx') as package:
            sheet = ET.fromstring(package.read('xl/worksheets/sheet1.xml'))
        cells = sheet.findall('.//' + SHEET + 'c')
        self.assertEqual([(cell.get('r'), cell.find('.//' + SHEET + 't').text) for cell in cells],
                         [('A1', 'first'), ('T25001', 'last')])

    def test_repeated_ods_records_are_compact(self):
        with ZipFile(ROOT / 'repeated-populated.ods') as package:
            content = ET.fromstring(package.read('content.xml'))
        rows = content.findall('.//' + TABLE + 'table-row')
        self.assertEqual(len(rows), 2)
        self.assertEqual(len(rows[0]), 20)
        self.assertEqual(rows[1].get(TABLE + 'number-rows-repeated'), '25000')
        self.assertEqual(rows[1][0].get(TABLE + 'number-columns-repeated'), '19')
        self.assertEqual(rows[1][1].get(TABLE + 'formula'), 'of:=1+1')
        text = '{urn:oasis:names:tc:opendocument:xmlns:text:1.0}p'
        self.assertEqual([item.text for item in content.iter(text)],
                         [f'Field {number:02}' for number in range(1, 21)] + ['populated', '2'])

    def test_large_text_rows_are_complete_and_ordered(self):
        for name, header in (('large-text-export.xlsx', False), ('large-record-export.xlsx', True)):
            with self.subTest(name=name), ZipFile(ROOT / name) as package:
                with package.open('xl/worksheets/sheet1.xml') as sheet:
                    values = []
                    for _, row in ET.iterparse(sheet, events=('end',)):
                        if row.tag == SHEET + 'row':
                            value = row.find('.//' + SHEET + 't')
                            self.assertIsNotNone(value)
                            values.append(value.text)
                            row.clear()
            if header:
                self.assertEqual(values.pop(0), 'Text')
            self.assertEqual(len(values), 340)
            self.assertGreater(sum(map(len, values)), 10 * 1024 * 1024)
            for number, value in enumerate(values, 1):
                self.assertEqual(len(value), 31997)
                self.assertEqual(value, 'x' * 31980 + f'-row-{number:08d}-end')


if __name__ == '__main__':
    unittest.main()
