"""Check that both public QR fixtures keep their distinct pages and texts."""
from pathlib import Path

import pytest

Image = pytest.importorskip('PIL.Image')
zxing = pytest.importorskip('zxingcpp')
pymupdf = pytest.importorskip('pymupdf')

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
    with pymupdf.open(ROOT / 'qr-pages.pdf') as document:
        assert len(document) == 3
        assert not document.embfile_count()
        assert all(not document.metadata[key] for key in ('author', 'subject', 'keywords', 'creator'))
        for page, expected in zip(document, (EXPECTED, set(), {'Treaner final page'})):
            pixmap = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)
            with Image.frombytes('RGB', (pixmap.width, pixmap.height), pixmap.samples) as image:
                assert codes(image) == expected
            assert not page.get_text() and not list(page.annots() or ())
