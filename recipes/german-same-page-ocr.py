"""Combine the existing selectable cover and German scan on one PDF page."""
from hashlib import sha256
from pathlib import Path
import sys

from pypdf import PdfReader, PdfWriter, Transformation

SOURCE = Path(__file__).resolve().parents[1] / 'samples/documents-and-records/german-mixed-ocr.pdf'
SOURCE_SHA = '1f0f4aabc1aba683721076c8159450e1dc18af9e6973e60e28c50175a9d7238c'


def create(output):
    if sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA:
        raise SystemExit('The mixed PDF does not match the recorded source.')
    source = PdfReader(SOURCE)
    writer = PdfWriter()
    page = writer.add_blank_page(640, 460)
    page.merge_page(source.pages[1])
    page.merge_transformed_page(source.pages[0], Transformation().translate(0, 120))
    writer.add_metadata({'/Title': 'Fictional same-page OCR fixture'})
    with Path(output).open('xb') as destination:
        writer.write(destination)
    writer.close()


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass a new output PDF path.')
    create(sys.argv[1])
