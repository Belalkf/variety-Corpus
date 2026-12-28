"""Keep the fictional comparison pair useful for word-highlight tests."""
from pathlib import Path


ROOT = Path(__file__).resolve().parent / 'samples/extended'


def test_only_one_word_changes_between_repeated_surroundings():
    before = (ROOT / 'repeated-words-before.txt').read_text(encoding='utf-8')
    after = (ROOT / 'repeated-words-after.txt').read_text(encoding='utf-8')
    assert before == '😀 ' + 'same ' * 300 + 'old' + ' same' * 300 + '\n'
    assert after == '😀 ' + 'same ' * 300 + 'new' + ' same' * 300 + '\n'
    assert len(before[:before.index('old')].encode('utf-16-le')) // 2 == 1503


def test_reversed_words_cover_a_long_stoppable_comparison():
    before = (ROOT / 'reversed-words-before.txt').read_text(encoding='utf-8').split()
    after = (ROOT / 'reversed-words-after.txt').read_text(encoding='utf-8').split()
    assert len(before) == len(set(before)) == 1600
    assert after == list(reversed(before))


def test_docx_pair_keeps_the_same_words_without_external_links():
    from xml.etree import ElementTree
    from zipfile import ZipFile

    namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    for side in ('before', 'after'):
        path = ROOT.parent / 'documents-and-records' / f'repeated-word-{side}.docx'
        with ZipFile(path) as archive:
            document = ElementTree.fromstring(archive.read('word/document.xml'))
            text = ''.join(node.text or '' for node in document.findall('.//w:t', namespace))
            assert text == (ROOT / f'repeated-words-{side}.txt').read_text(encoding='utf-8').rstrip('\n')
            assert not any(name.startswith('word/media/') for name in archive.namelist())
            assert not any(b'TargetMode="External"' in archive.read(name)
                           for name in archive.namelist() if name.endswith('.rels'))
