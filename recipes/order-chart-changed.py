"""Make the paired workbook while keeping unrelated package parts unchanged."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
original = root / 'samples/workshop-documents/order-chart-rich.xlsx'
changed = root / 'samples/workshop-documents/order-chart-count-changed.xlsx'
expected = 'bf1b912382259998eb89a3c2cfedfc287e8c0573471034856bc0360c953d7933'
if sha256(original.read_bytes()).hexdigest() != expected:
    raise SystemExit('The source workbook does not match the recorded original.')
changes = {
    'xl/worksheets/sheet1.xml': (
        (b'<c r="B2" s="0" t="n"><v>2</v></c>', b'<c r="B2" s="0" t="n"><v>3</v></c>'),
        (b'<f aca="false">B2*12</f><v>24</v>', b'<f aca="false">B2*12</f><v>36</v>'),
        (b'<f aca="false">SUM(B2:B3)</f><v>7</v>', b'<f aca="false">SUM(B2:B3)</f><v>8</v>'),
    ),
    'xl/charts/chart1.xml': (
        (b'<c:pt idx="0"><c:v>2</c:v></c:pt>', b'<c:pt idx="0"><c:v>3</c:v></c:pt>'),
        (b'<c:pt idx="0"><c:v>24</c:v></c:pt>', b'<c:pt idx="0"><c:v>36</c:v></c:pt>'),
        (b'<c:pt idx="1"><c:v>7</c:v></c:pt>', b'<c:pt idx="1"><c:v>8</c:v></c:pt>'),
    ),
}
buffer = BytesIO()
with ZipFile(original) as source, ZipFile(buffer, 'w') as destination:
    for info in source.infolist():
        data = source.read(info)
        for old, new in changes.get(info.filename, ()):
            if data.count(old) != 1:
                raise SystemExit(f'Expected exactly one match in {info.filename}.')
            data = data.replace(old, new)
        destination.writestr(info, data)
data = buffer.getvalue()
if changed.exists():
    if changed.read_bytes() != data:
        raise SystemExit('The existing paired workbook differs; it was not replaced.')
else:
    with changed.open('xb') as output:
        output.write(data)
print(sha256(data).hexdigest(), len(data))
