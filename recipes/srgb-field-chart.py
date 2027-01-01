"""Make a fictional photo-style chart with an sRGB profile and print density."""
import argparse
from pathlib import Path
from PIL import Image, ImageCms, ImageDraw

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output', type=Path, help='New JPEG file')
output = parser.parse_args().output
image = Image.new('RGB', (960, 600))
pixels = image.load()
for y in range(image.height):
    for x in range(image.width):
        pixels[x, y] = (32 + x * 180 // image.width, 25 + y * 150 // image.height, 130 + (x + y) * 70 // (image.width + image.height))
draw = ImageDraw.Draw(image)
draw.rectangle((48, 48, 912, 552), outline=(250, 245, 230), width=4)
for i, color in enumerate(((230, 65, 50), (255, 195, 40), (45, 165, 100), (55, 110, 220))):
    draw.rounded_rectangle((80 + 205 * i, 200, 245 + 205 * i, 410), radius=20, fill=color)
draw.text((80, 90), 'FICTIONAL FIELD COLOUR CHART', fill=(255, 255, 255))
profile = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
with output.open('xb') as stream:
    image.save(stream, 'JPEG', quality=96, subsampling=0, dpi=(300, 300), icc_profile=profile)
