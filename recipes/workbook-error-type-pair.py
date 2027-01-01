"""Create fictional workbooks differing only in a spreadsheet cell's type."""
import argparse
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for two new XLSX files')
root = parser.parse_args().output_dir
if not root.is_dir():
    parser.error('The output folder must already exist.')
outputs = tuple(root / f'workbook-result-{suffix}.xlsx' for suffix in ('error', 'text'))
if any(path.exists() or path.is_symlink() for path in outputs):
    parser.error('Choose a folder without the output files.')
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
    with (root / f'workbook-result-{suffix}.xlsx').open('xb') as output:
        workbook.save(output)
    workbook.close()
