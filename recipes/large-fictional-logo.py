"""Make the fictional CC0 high-entropy logo at a new path."""
from pathlib import Path
from random import Random
import sys

from PIL import Image, ImageDraw


def main(output):
    pixels = Random(20270101).randbytes(1024 * 1024 * 3)
    with Image.frombytes('RGB', (1024, 1024), pixels) as image:
        draw = ImageDraw.Draw(image)
        draw.rectangle((288, 288, 735, 735), fill='white')
        draw.rectangle((430, 370, 490, 650), fill='black')
        draw.rectangle((430, 590, 615, 650), fill='black')
        with Path(output).open('xb') as target:
            image.save(target, format='PNG', compress_level=6)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass a new output path.')
    main(sys.argv[1])
