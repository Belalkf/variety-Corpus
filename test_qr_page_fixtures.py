"""Check that both public QR fixtures keep their distinct pages and texts."""
from collections import Counter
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


def test_repeated_rotated_qr_image():
    with Image.open(ROOT / 'qr-repeated-rotated.png') as image:
        assert image.size == (720, 480) and image.mode == 'RGB' and not image.info
        results = zxing.read_barcodes(image, formats=zxing.BarcodeFormat.QRCode,
                                       text_mode=zxing.TextMode.Plain)
    assert Counter(code.text for code in results) == Counter({
        'Treaner repeated 42': 3, 'Treaner rotated 90': 1,
        'Grüße aus Köln': 1, 'https://example.test/qr?x=1&y=two': 1,
    })
    assert {code.orientation for code in results} == {0, 90, -90, 180}


def test_repeated_qr_review_guide():
    text = (ROOT / 'qr-repeated-rotated-review.md').read_text(encoding='utf-8')
    assert '(qr-repeated-rotated.png)' in text
    assert text.count('`Treaner repeated 42`') == 3
    assert '`Grüße aus Köln`' in text and '`https://example.test/qr?x=1&y=two`' in text
