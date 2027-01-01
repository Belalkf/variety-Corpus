"""Derive a timing-only WebP change from the original fictional corpus animation."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for a new WebP file')
args = parser.parse_args()
if not args.output_dir.is_dir():
    parser.error('The output folder must already exist.')

root = Path(__file__).resolve().parents[1]
source = root / 'samples/extended/motion-bars.webp'
target = args.output_dir / 'motion-bars-timing-changed.webp'
data = bytearray(source.read_bytes())
if data[:4] != b'RIFF' or data[8:12] != b'WEBP':
    raise ValueError('Expected the original RIFF WebP.')
position = 12
frames = []
while position < len(data):
    if position + 8 > len(data):
        raise ValueError('Truncated chunk header.')
    size = int.from_bytes(data[position + 4:position + 8], 'little')
    end = position + 8 + size
    if end > len(data):
        raise ValueError('Truncated chunk.')
    if data[position:position + 4] == b'ANMF':
        if size < 16:
            raise ValueError('Invalid frame header.')
        frames.append(position + 8 + 12)
    position = end + size % 2
if position != len(data) or len(frames) != 2 or int.from_bytes(data[frames[1]:frames[1]+3], 'little') != 350:
    raise ValueError('Expected the known two-frame input and 350 ms second frame.')
data[frames[1]:frames[1]+3] = (1250).to_bytes(3, 'little')
with target.open('xb') as output:
    output.write(data)
