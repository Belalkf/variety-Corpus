"""Change only the WebP ANIM loop count in the fictional animation."""
from pathlib import Path
root = Path(__file__).resolve().parents[1]
source = root / 'samples/extended/motion-bars.webp'
target = root / 'samples/extended/motion-bars-loop-changed.webp'
data = bytearray(source.read_bytes())
if data[:4] != b'RIFF' or data[8:12] != b'WEBP':
    raise ValueError('Expected the original RIFF WebP.')
position = 12
found = []
while position < len(data):
    if position + 8 > len(data):
        raise ValueError('Truncated chunk header.')
    size = int.from_bytes(data[position + 4:position + 8], 'little')
    end = position + 8 + size
    if end > len(data):
        raise ValueError('Truncated chunk.')
    if data[position:position + 4] == b'ANIM':
        if size != 6:
            raise ValueError('Invalid animation header.')
        found.append(position + 12)
    position = end + size % 2
if position != len(data) or len(found) != 1 or int.from_bytes(data[found[0]:found[0]+2], 'little') != 1:
    raise ValueError('Expected a single animation header with one play.')
data[found[0]:found[0]+2] = (0).to_bytes(2, 'little')
target.write_bytes(data)
