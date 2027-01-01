"""Make the fictional transparent dashboard image in Variety Corpus."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output', type=Path, help='New PNG file')
output = parser.parse_args().output
image = Image.new('RGBA', (960, 600), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)
draw.rounded_rectangle((36, 36, 924, 564), radius=32, fill=(19, 51, 66, 228))
draw.rounded_rectangle((60, 60, 900, 132), radius=16, fill=(40, 100, 115, 255))
draw.text((84, 84), 'FIELD OBSERVATIONS', fill=(255, 255, 255, 255))
for i in range(3):
    left = 60 + i * 280
    draw.rounded_rectangle((left, 155, left + 260, 530), radius=16, fill=(230, 245, 239, 190))
    draw.rectangle((left + 20, 200, left + 240, 202), fill=(24, 80, 90, 150))
    draw.text((left + 20, 175), f'STATION {i + 1}', fill=(16, 54, 60, 255))
    for j in range(5):
        draw.rounded_rectangle((left + 20, 225 + j * 50, left + 30 + (j + i + 1) * 28, 251 + j * 50), radius=7, fill=(32 + i * 40, 120 + j * 15, 135, 80 + j * 30))
with output.open('xb') as stream:
    image.save(stream, format='PNG', compress_level=1)
