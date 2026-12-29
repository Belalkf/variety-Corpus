from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/documents-and-records/utf8-bom-notes.md'


def test_utf8_bom_crlf_and_no_final_newline():
    data = SAMPLE.read_bytes()
    assert data.startswith(b'\xef\xbb\xbf')
    assert b'\n' not in data.replace(b'\r\n', b'')
    assert not data.endswith(b'\n')
    text = data.decode('utf-8-sig')
    assert text.startswith('# Sample notes\r\n')
    assert 'العربية 🧭' in text and '`x < y`' in text
