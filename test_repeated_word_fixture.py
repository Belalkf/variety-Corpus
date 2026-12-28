"""Keep the fictional comparison pair useful for word-highlight tests."""
from pathlib import Path


ROOT = Path(__file__).resolve().parent / 'samples/extended'


def test_only_one_word_changes_between_repeated_surroundings():
    before = (ROOT / 'repeated-words-before.txt').read_text(encoding='utf-8')
    after = (ROOT / 'repeated-words-after.txt').read_text(encoding='utf-8')
    assert before == '😀 ' + 'same ' * 300 + 'old' + ' same' * 300 + '\n'
    assert after == '😀 ' + 'same ' * 300 + 'new' + ' same' * 300 + '\n'
    assert len(before[:before.index('old')].encode('utf-16-le')) // 2 == 1503
