"""Convert the fictional RGB16 PNG to TIFF using ImageMagick 7.1.2-5 Q16-HDRI."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def make_image():
    source = ROOT / 'samples/extended/rgb16-precision-chart.png'
    return subprocess.check_output(['magick', str(source), '-strip', '-depth', '16', '-compress', 'zip', 'tiff:-'], timeout=20)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass the destination TIFF path.')
    with Path(sys.argv[1]).open('xb') as output:
        output.write(make_image())
