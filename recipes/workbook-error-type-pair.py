"""Create fictional workbooks differing only in a spreadsheet cell's type."""
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook

root = Path(__file__).resolve().parents[1] / 'samples/workshop-documents'
for suffix, kind in (('error', 'e'), ('text', 's')):
    workbook = Workbook()
    workbook.properties.creator = 'Variety Corpus'
    workbook.properties.lastModifiedBy = 'Variety Corpus'
    workbook.properties.created = workbook.properties.modified = datetime(2020, 1, 1)
    sheet = workbook.active
    sheet.title = 'Results'
    sheet.append(['Item', 'Result'])
    sheet.append(['Pump', '#DIV/0!'])
    sheet['B2'].data_type = kind
    workbook.save(root / f'workbook-result-{suffix}.xlsx')
    workbook.close()
