"""Change only the WebP ANIM loop count in the fictional animation."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for a new WebP file')
args = parser.parse_args()
if not args.output_dir.is_dir():
    parser.error('The output folder must already exist.')
root = Path(__file__).resolve().parents[1]
source = root / 'samples/extended/motion-bars.webp'
target = args.output_dir / 'motion-bars-loop-changed.webp'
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
with target.open('xb') as output:
    output.write(data)
