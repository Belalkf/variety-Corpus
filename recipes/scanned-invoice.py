"""Create a fictional, image-only two-page PDF for OCR checks."""
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont


def page(size, title, lines):
    image = Image.new('RGB', size, (248, 247, 243))
    draw = ImageDraw.Draw(image)
    heading = ImageFont.load_default(size=48)
    body = ImageFont.load_default(size=34)
    draw.text((90, 90), title, font=heading, fill=(20, 20, 20))
    draw.line((90, 160, size[0] - 90, 160), fill=(80, 80, 80), width=3)
    for index, line in enumerate(lines):
        draw.text((90, 215 + index * 75), line, font=body, fill=(25, 25, 25))
    return image


def create(output):
    first = page((1224, 1584), 'FICTIONAL INVOICE', [
        'Workshop Supply - Invoice 2468', 'Date: 2026-03-14',
        'Paper bundle             2 x 14.00', 'Ink cartridge            1 x 30.00',
        'Total                    58.00', 'This document is fictional.',
    ])
    second = page((1584, 1224), 'PAYMENT RECORD', [
        'Invoice 2468 - Page 2', 'Reference: TEST-7291',
        'Amount received: 58.00', 'Balance due: 0.00',
        'For software testing only.',
    ])
    try:
        with Path(output).open('xb') as stream:
            first.save(stream, format='PDF', save_all=True, append_images=[second], resolution=144,
                       title='Fictional scanned invoice', creationDate=None, modDate=None)
    finally:
        first.close()
        second.close()


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass a new output PDF path.')
    create(sys.argv[1])
