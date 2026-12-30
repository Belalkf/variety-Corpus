"""Create a fictional PDF with selectable English and scanned German pages."""
from hashlib import sha256
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject, NumberObject


def names(**items):
    return DictionaryObject({NameObject('/' + key): value for key, value in items.items()})


def stream(writer, data, **items):
    result = DecodedStreamObject()
    result.set_data(data)
    result.update(names(**items))
    return writer._add_object(result.flate_encode())


def create(output, font_path):
    expected = '3fdf69cabf06049ea70a00b5919340e2ce1e6d02b0cc3c4b44fb6801bd1e0d22'
    if sha256(Path(font_path).read_bytes()).hexdigest() != expected:
        raise SystemExit('The DejaVu Sans font does not match the recorded version.')
    writer = PdfWriter()
    native = writer.add_blank_page(640, 320)
    font = writer._add_object(names(Type=NameObject('/Font'), Subtype=NameObject('/Type1'),
                                    BaseFont=NameObject('/Helvetica')))
    native[NameObject('/Resources')] = names(Font=names(F1=font))
    native[NameObject('/Contents')] = stream(writer, b'BT /F1 24 Tf 48 250 Td (Selectable cover page 1) Tj ET')
    with Image.new('L', (1200, 600), 255) as image:
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(str(font_path), size=64)
        draw.multiline_text((100, 160), 'Straße für Gäste\nÖffnung um acht Uhr.', font=font, fill=0, spacing=28)
        scan = writer.add_blank_page(640, 340)
        image_ref = stream(writer, image.tobytes(), Type=NameObject('/XObject'), Subtype=NameObject('/Image'),
                           Width=NumberObject(image.width), Height=NumberObject(image.height),
                           ColorSpace=NameObject('/DeviceGray'), BitsPerComponent=NumberObject(8))
        scan[NameObject('/Resources')] = names(XObject=names(Im=image_ref))
        scan[NameObject('/Contents')] = stream(writer, b'q 600 0 0 300 20 20 cm /Im Do Q')
    writer.add_metadata({'/Title': 'Fictional German OCR fixture'})
    with Path(output).open('xb') as destination:
        writer.write(destination)
    writer.close()


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Pass a new output PDF path and the recorded DejaVu Sans font path.')
    create(sys.argv[1], sys.argv[2])
