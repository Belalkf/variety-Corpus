"""Change only the second delay in the known fictional GIF fixture."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for a new GIF file')
args = parser.parse_args()
if not args.output_dir.is_dir():
    parser.error('The output folder must already exist.')
root = Path(__file__).resolve().parents[1] / 'samples/extended'
data = (root / 'moving-marker.gif').read_bytes()
old = bytes.fromhex('21 f9 04 09 18 00 00 00')
new = bytes.fromhex('21 f9 04 09 5a 00 00 00')
assert data.count(old) == 1
with (args.output_dir / 'moving-marker-timing-changed.gif').open('xb') as output:
    output.write(data.replace(old, new, 1))
