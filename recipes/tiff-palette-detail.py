"""Make a fictional indexed TIFF with extra 16-bit palette detail using Pillow 13."""
from io import BytesIO
from pathlib import Path
import struct
import sys

from PIL import Image


def make_image():
    with Image.new('P', (16, 12)) as image, BytesIO() as stream:
        image.putpalette([18, 86, 154, 90, 40, 10, 4, 150, 70] + [0] * 759)
        image.putdata([(x // 4 + y // 4) % 3 for y in range(12) for x in range(16)])
        image.save(stream, format='TIFF')
        data = bytearray(stream.getvalue())
    endian = '<' if data[:2] == b'II' else '>'
    directory, = struct.unpack_from(endian + 'I', data, 4)
    count, = struct.unpack_from(endian + 'H', data, directory)
    for index in range(count):
        tag, kind, length, offset = struct.unpack_from(endian + 'HHII', data, directory + 2 + index * 12)
        if tag == 320 and kind == 3 and length == 768:
            struct.pack_into(endian + 'H', data, offset, 0x1234)
            return bytes(data)
    raise ValueError('The TIFF color map was not found in the generated image.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass the destination TIFF path.')
    with Path(sys.argv[1]).open('xb') as output:
        output.write(make_image())
