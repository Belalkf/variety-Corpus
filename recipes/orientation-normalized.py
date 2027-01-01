"""Create the lossless, visually oriented partner of the fictional JPEG."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for a new PNG file')
args = parser.parse_args()
if not args.output_dir.is_dir():
    parser.error('The output folder must already exist.')
root = Path(__file__).resolve().parents[1] / 'samples/structure'
with Image.open(root / 'rotated-exif.jpg') as source:
    oriented = ImageOps.exif_transpose(source)
    clean = Image.frombytes('RGB', oriented.size, oriented.tobytes())
    with (args.output_dir / 'rotated-exif-normalized.png').open('xb') as output:
        clean.save(output, format='PNG')
