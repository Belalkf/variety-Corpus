"""Make the audit derivative by changing one formula and no other ZIP member."""
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1] / 'samples/workshop-documents'
source, output = root/'fictional-formula-audit.xlsx', root/'fictional-formula-audit-changed.xlsx'
old = b"<f>D4*'Rates'!$B$2</f>"
new = b"<f>D4*'Rates'!$B$2*2</f>"
if output.exists():
    raise SystemExit('Output already exists; preserve it.')
with ZipFile(source) as before, ZipFile(output, 'w') as after:
    for item in before.infolist():
        data = before.read(item.filename)
        if item.filename == 'xl/worksheets/sheet1.xml':
            if data.count(old) != 1:
                raise ValueError('Expected exactly one formula to change.')
            data = data.replace(old, new)
        after.writestr(item, data)
