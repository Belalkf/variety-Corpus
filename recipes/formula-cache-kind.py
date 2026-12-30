"""Make two audit derivatives differing only in D6's stored result type."""
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1] / 'samples/workshop-documents'
source = root / 'fictional-formula-audit.xlsx'
old = b'<c r="D6"><f>1/0</f><v></v></c>'
for kind, label in [('e', 'error'), ('str', 'text')]:
    replacement = f'<c r="D6" t="{kind}"><f>1/0</f><v>#DIV/0!</v></c>'.encode()
    with ZipFile(source) as incoming, ZipFile(root / f'fictional-formula-cache-{label}.xlsx', 'w') as outgoing:
        for entry in incoming.infolist():
            data = incoming.read(entry.filename)
            if entry.filename == 'xl/worksheets/sheet1.xml':
                assert data.count(old) == 1
                data = data.replace(old, replacement)
            outgoing.writestr(entry, data)
