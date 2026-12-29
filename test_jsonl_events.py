import json
from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/structure/field-events.jsonl'


def test_event_stream_can_be_replayed():
    lines = SAMPLE.read_text(encoding='utf-8').splitlines()
    events = [json.loads(line) for line in lines]
    assert len(events) == 6
    assert [event['at'] for event in events] == sorted(event['at'] for event in events)
    state = {}
    for event in events:
        item = state.setdefault(event['id'], {})
        item.update({key: value for key, value in event.items()
                     if key not in ('id', 'event', 'at')})
    assert state['0042']['value'] == 13
    assert state['0042']['accepted'] is True
    assert state['0042']['tags'] == ['water', 'مراجعة']
    assert state['0042']['note'] is None
    assert state['0042']['reason'] == 'Gauge recalibrated\nafter inspection'
    assert state['0043']['value'] == 0
    assert state['0043']['note'] == ''
    assert state['0043']['tags'] == []


def test_ndjson_contains_distinct_json_value_types():
    sample = SAMPLE.with_name('mixed-values.ndjson')
    data = sample.read_bytes()
    assert data.endswith(b'\n')
    values = [json.loads(line) for line in data.decode('utf-8').splitlines()]
    assert values == [
        {'id': '0042', 'reading': 13, 'unit': 'L'}, [1, 2, {'label': 'العربية'}],
        'a string with an escaped\nnewline', None, False, 0, {'empty': [], 'note': ''},
    ]
