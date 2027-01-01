"""Generate a fictional RGB16 precision chart with PyPNG 0.20220715.0."""
from io import BytesIO
from pathlib import Path
import sys

import png

WIDTH, HEIGHT = 64, 48


def pixels(x, y):
    return ((x * 1003 + y * 17) % 65536,
            (x * 313 + y * 997 + 1) % 65536,
            (x * 73 + y * 557 + 257) % 65536)


def make_image():
    rows = ([channel for x in range(WIDTH) for channel in pixels(x, y)] for y in range(HEIGHT))
    output = BytesIO()
    png.Writer(WIDTH, HEIGHT, greyscale=False, bitdepth=16).write(output, rows)
    return output.getvalue()


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass the destination PNG path.')
    with Path(sys.argv[1]).open('xb') as output:
        output.write(make_image())
