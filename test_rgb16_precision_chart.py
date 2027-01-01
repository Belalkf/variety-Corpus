"""Check PNG structure and exact fictional 16-bit sample values independently."""
from pathlib import Path
import struct
import zlib

IMAGE = Path(__file__).parent / 'samples/extended/rgb16-precision-chart.png'


def test_rgb16_samples_and_no_hidden_metadata():
    data = IMAGE.read_bytes()
    assert data.startswith(b'\x89PNG\r\n\x1a\n')
    index, chunks, compressed = 8, [], bytearray()
    while index < len(data):
        length, = struct.unpack_from('>I', data, index)
        kind = data[index + 4:index + 8]
        payload = data[index + 8:index + 8 + length]
        checksum, = struct.unpack_from('>I', data, index + 8 + length)
        assert zlib.crc32(kind + payload) == checksum
        chunks.append(kind)
        if kind == b'IHDR':
            assert struct.unpack('>IIBBBBB', payload) == (64, 48, 16, 2, 0, 0, 0)
        if kind == b'IDAT':
            compressed.extend(payload)
        index += 12 + length
    assert index == len(data) and chunks == [b'IHDR', b'IDAT', b'IEND']
    raw = zlib.decompress(compressed)
    assert len(raw) == 48 * (1 + 64 * 6)
    for y in range(48):
        row = raw[y * 385:(y + 1) * 385]
        assert row[0] == 0
        for x in range(64):
            expected = ((x * 1003 + y * 17) % 65536,
                        (x * 313 + y * 997 + 1) % 65536,
                        (x * 73 + y * 557 + 257) % 65536)
            assert struct.unpack_from('>HHH', row, 1 + x * 6) == expected
