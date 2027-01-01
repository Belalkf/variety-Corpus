"""Make the fictional CC0 repeated and rotated QR fixture at a new path."""
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image
import segno


def main(output):
    values = ('Treaner repeated 42', 'Treaner repeated 42', 'Treaner rotated 90',
              'Treaner repeated 42', 'Grüße aus Köln', 'https://example.test/qr?x=1&y=two')
    rotations = (0, 90, 90, 180, 270, 0)
    with Image.new('RGB', (720, 480), 'white') as canvas:
        for index, (value, angle) in enumerate(zip(values, rotations)):
            data = BytesIO()
            segno.make(value, error='m', micro=False).save(data, kind='png', scale=4, border=4)
            data.seek(0)
            with Image.open(data) as raw, raw.convert('RGB') as image, image.rotate(angle) as rotated:
                left = index % 3 * 240 + (240 - rotated.width) // 2
                top = index // 3 * 240 + (240 - rotated.height) // 2
                canvas.paste(rotated, (left, top))
        with Path(output).open('xb') as target:
            canvas.save(target, format='PNG')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass a new output path.')
    main(sys.argv[1])
