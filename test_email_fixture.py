from email import policy
from email.parser import BytesParser
from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/extended/fictional-field-reply.eml'


def test_fictional_reply_structure_and_content():
    data = SAMPLE.read_bytes()
    assert b'\r\n' in data and b'\n' not in data.replace(b'\r\n', b'')
    message = BytesParser(policy=policy.default).parsebytes(data)
    parts = list(message.walk())
    assert not any(part.defects for part in parts)
    assert [part.get_content_type() for part in parts] == [
        'multipart/mixed', 'multipart/alternative', 'text/plain',
        'multipart/related', 'text/html', 'image/svg+xml', 'text/csv',
    ]
    assert message['In-Reply-To'] == message['References'] == '<report-1@example.invalid>'
    assert str(message['Subject']) == 'Re: Field notes — مراجعة'
    assert 'المراجعة جاهزة' in parts[2].get_content()
    assert 'cid:status@example.invalid' in parts[4].get_content()
    assert parts[5]['Content-ID'] == '<status@example.invalid>'
    assert parts[5].get_content_disposition() == 'inline'
    assert parts[6].get_filename() == 'ملاحظات.csv'
    assert parts[6].get_payload(decode=True) == b'station,count\nNorth,12\nSouth,8\n'
    assert all(address.addr_spec.endswith('@example.invalid')
               for name in ('From', 'To') for address in message[name].addresses)
    assert b'filename*=' in data and b'/Users/' not in data
