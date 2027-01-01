"""Check that both public QR fixtures keep their distinct pages and texts."""
from pathlib import Path

import pytest

Image = pytest.importorskip('PIL.Image')
zxing = pytest.importorskip('zxingcpp')

ROOT = Path(__file__).resolve().parent / 'samples/extended'
EXPECTED = {f'Treaner synthetic QR {number:02d}' for number in range(1, 26)}


def codes(image):
    found = zxing.read_barcodes(image, formats=zxing.BarcodeFormat.QRCode,
                                text_mode=zxing.TextMode.Plain)
    return {item.text for item in found}


def test_tiff_qr_pages():
    with Image.open(ROOT / 'qr-pages.tiff') as image:
        assert image.n_frames == 3
        for index, expected in enumerate((EXPECTED, set(), {'Treaner final page'})):
            image.seek(index)
            assert all(key not in image.tag_v2 for key in (269, 270, 271, 272, 305, 306, 315, 33432, 34853))
            assert codes(image) == expected


def test_pdf_qr_pages():
    pdfium = pytest.importorskip('pypdfium2')
    pypdf = pytest.importorskip('pypdf')
    path = ROOT / 'qr-pages.pdf'
    reader = pypdf.PdfReader(path)
    assert len(reader.pages) == 3
    assert not reader.attachments
    assert all(not reader.metadata.get(key) for key in ('/Author', '/Subject', '/Keywords', '/Creator'))
    assert all(not page.extract_text() and not page.get('/Annots') for page in reader.pages)
    document = pdfium.PdfDocument(path)
    try:
        assert len(document) == 3
        for index, expected in enumerate((EXPECTED, set(), {'Treaner final page'})):
            page = document[index]
            try:
                found = set()
                # Rasterization can affect which of the small codes a reader finds.
                for scale in (2, 3):
                    bitmap = page.render(scale=scale)
                    try:
                        with bitmap.to_pil() as image:
                            found.update(codes(image))
                    finally:
                        bitmap.close()
                assert found == expected
            finally:
                page.close()
    finally:
        document.close()
