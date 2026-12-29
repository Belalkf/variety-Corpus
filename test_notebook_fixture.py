import json
from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/structure/field-notebook.ipynb'


def test_notebook_covers_cells_and_saved_output():
    notebook = json.loads(SAMPLE.read_text(encoding='utf-8'))
    assert (notebook['nbformat'], notebook['nbformat_minor']) == (4, 5)
    cells = notebook['cells']
    assert len({cell['id'] for cell in cells}) == len(cells)
    assert [cell['cell_type'] for cell in cells] == ['markdown', 'code', 'code', 'code', 'raw']
    assert 'مراجعة' in ''.join(cells[0]['source'])
    outputs = cells[1]['outputs']
    assert [item['output_type'] for item in outputs] == ['stream', 'display_data', 'execute_result']
    assert outputs[1]['data']['text/html'] == ['<strong>13 L</strong>']
    assert outputs[2]['execution_count'] == cells[1]['execution_count'] == 1
    assert cells[2]['outputs'][0]['ename'] == 'ZeroDivisionError'
    assert cells[3]['execution_count'] is None and cells[3]['outputs'] == []
    assert all('/Users/' not in line for cell in cells for output in cell.get('outputs', [])
               for line in output.get('traceback', []))
