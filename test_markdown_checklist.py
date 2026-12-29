from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/documents-and-records/preview-checklist.md'


def test_checklist_keeps_distinct_preview_cases():
    text = SAMPLE.read_text(encoding='utf-8')
    for case in ('العربية', '[x]', '[ ]', '```python', '[^note]', '<details>',
                 '| Station | Count |', '![sample label](missing-sample.png)',
                 'backslash has a hard break.\\\n', 'example.invalid'):
        assert case in text
    assert text.count('```') == 2
    assert '/Users/' not in text
