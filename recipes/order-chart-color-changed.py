"""Make a workbook that changes only a chart's series color."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
original = root / 'samples/workshop-documents/order-chart-rich.xlsx'
changed = root / 'samples/workshop-documents/order-chart-color-changed.xlsx'
expected = 'bf1b912382259998eb89a3c2cfedfc287e8c0573471034856bc0360c953d7933'
if sha256(original.read_bytes()).hexdigest() != expected:
    raise SystemExit('The source workbook does not match the recorded original.')
old, new = b'<a:srgbClr val="004586"/>', b'<a:srgbClr val="B33220"/>'
buffer = BytesIO()
with ZipFile(original) as source, ZipFile(buffer, 'w') as destination:
    for info in source.infolist():
        data = source.read(info)
        if info.filename == 'xl/charts/chart1.xml':
            if data.count(old) != 1:
                raise SystemExit('The original chart color was not found exactly once.')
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
