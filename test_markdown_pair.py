from pathlib import Path


ROOT = Path(__file__).parent / 'samples/documents-and-records'


def test_preview_checklist_pair_has_only_named_changes():
    before = (ROOT / 'preview-checklist.md').read_text(encoding='utf-8')
    after = (ROOT / 'preview-checklist-updated.md').read_text(encoding='utf-8')
    for old, new in (('| North | 13 |', '| North | 15 |'),
                     ('- [ ] Open task.', '- [x] Open task.'),
                     ('print(message)', 'print(message.upper())')):
        assert before.count(old) == 1 and after.count(new) == 1
        before = before.replace(old, new)
    assert before == after
