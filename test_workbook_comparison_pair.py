"""Check the changed cell and dependent caches in the rich workbook pair."""
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent / 'samples/workshop-documents'
SHEET = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
CHART = {'c': 'http://schemas.openxmlformats.org/drawingml/2006/chart'}


def test_workbook_pair_keeps_other_parts_and_updates_caches():
    with ZipFile(ROOT / 'order-chart-rich.xlsx') as before, ZipFile(ROOT / 'order-chart-count-changed.xlsx') as after:
        names = set(before.namelist())
        assert names == set(after.namelist())
        changed = {name for name in names if before.read(name) != after.read(name)}
        assert changed == {'xl/worksheets/sheet1.xml', 'xl/charts/chart1.xml'}
        for archive, expected in ((before, ('2', '24', '7')), (after, ('3', '36', '8'))):
            sheet = ET.fromstring(archive.read('xl/worksheets/sheet1.xml'))
            def cell(address):
                return sheet.find(f'.//s:c[@r="{address}"]', SHEET)
            assert tuple(cell(address).find('s:v', SHEET).text for address in ('B2', 'C2', 'C3')) == expected
            assert cell('C2').find('s:f', SHEET).text == 'B2*12'
            assert cell('C3').find('s:f', SHEET).text == 'SUM(B2:B3)'
            chart = ET.fromstring(archive.read('xl/charts/chart1.xml'))
            series = chart.findall('.//c:barChart/c:ser', CHART)
            cached = [[point.find('c:v', CHART).text for point in s.findall('.//c:numCache/c:pt', CHART)] for s in series]
            assert cached == [[expected[0], '5'], [expected[1], expected[2]]]


def test_chart_color_pair_changes_one_chart_value_only():
    with ZipFile(ROOT / 'order-chart-rich.xlsx') as before, ZipFile(ROOT / 'order-chart-color-changed.xlsx') as after:
        names = set(before.namelist())
        assert names == set(after.namelist())
        changed = {name for name in names if before.read(name) != after.read(name)}
        assert changed == {'xl/charts/chart1.xml'}
        old = before.read('xl/charts/chart1.xml')
        new = after.read('xl/charts/chart1.xml')
        color = b'<a:srgbClr val="004586"/>'
        assert old.count(color) == 1
        assert new == old.replace(color, b'<a:srgbClr val="B33220"/>')
