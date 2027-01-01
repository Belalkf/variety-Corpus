"""Draw a fictional heatmap with small numbers and deliberately blank cells."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

VALUES = (
    ('12.04', '12.40', '', '0.08'),
    ('5.60', '', '5.06', '-0.8'),
    ('', '102', '10.2', '0.00'),
)
COLORS = ((231, 239, 247), (220, 236, 229), (244, 235, 220), (239, 227, 233))


def create(output):
    image = Image.new('RGB', (760, 420), 'white')
    try:
        draw = ImageDraw.Draw(image)
        title = ImageFont.load_default(size=22)
        header = ImageFont.load_default(size=16)
        number = ImageFont.load_default(size=13)
        draw.text((40, 30), 'Fictional test measurements', font=title, fill=(20, 25, 30))
        draw.text((40, 65), 'Units: fictional; blank means no entry', font=header, fill=(55, 60, 65))
        for column, label in enumerate(('North', 'South', 'East', 'West')):
            draw.text((145 + column * 145, 105), label, font=header, fill=(20, 25, 30), anchor='mt')
        for row, values in enumerate(VALUES):
            y = 140 + row * 70
            draw.text((47, y + 22), f'Run {row + 1}', font=header, fill=(20, 25, 30))
            for column, value in enumerate(values):
                x = 95 + column * 145
                draw.rectangle((x, y, x + 120, y + 55), fill=COLORS[column], outline=(90, 100, 110), width=1)
                if value:
                    draw.text((x + 60, y + 27), value, font=number, fill=(15, 20, 25), anchor='mm')
        with Path(output).open('xb') as stream:
            image.save(stream, format='PNG')
    finally:
        image.close()


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass a new output PNG path.')
    create(sys.argv[1])
