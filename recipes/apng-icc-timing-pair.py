"""Add the fictional chart's sRGB profile to both APNG controls."""
import argparse
from pathlib import Path
import struct
import zlib
from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for two new PNG files')
args = parser.parse_args()
if not args.output_dir.is_dir():
    parser.error('The output folder must already exist.')
root = Path(__file__).resolve().parents[1] / 'samples/extended'
pairs = (('animated-alpha.png', 'animated-alpha-icc.png'),
         ('animated-alpha-timing-changed.png', 'animated-alpha-icc-timing-changed.png'))
if any((args.output_dir / target).exists() or (args.output_dir / target).is_symlink() for _, target in pairs):
    parser.error('Choose a folder without the output files.')
with Image.open(root / 'srgb-field-chart.jpg') as chart:
    profile = chart.info['icc_profile']
payload = b'sRGB\x00\x00' + zlib.compress(profile)
kind = b'iCCP'
chunk = struct.pack('>I', len(payload)) + kind + payload + struct.pack('>I', zlib.crc32(kind + payload) & 0xffffffff)
for source, target in pairs:
    png = (root / source).read_bytes()
    if png[:8] != b'\x89PNG\r\n\x1a\n' or png[12:16] != b'IHDR':
        raise ValueError('Expected a PNG with an IHDR header.')
    end = 8 + 12 + struct.unpack_from('>I', png, 8)[0]
    with (args.output_dir / target).open('xb') as output:
        output.write(png[:end] + chunk + png[end:])
