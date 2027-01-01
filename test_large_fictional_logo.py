"""Check the fictional high-entropy image used for large-logo intake."""
from hashlib import sha256
from pathlib import Path

import pytest

Image = pytest.importorskip('PIL.Image')
SOURCE = Path(__file__).parent / 'samples/extended/large-fictional-logo.png'


def test_large_logo_identity_and_content():
    data = SOURCE.read_bytes()
    assert len(data) == 2553615
    assert sha256(data).hexdigest() == 'e348ede87b4c1f1f9b64250de99ea292867cd15e03558ed6d3f4b4d593e239b3'
    with Image.open(SOURCE) as image:
        assert image.size == (1024, 1024)
        assert image.mode == 'RGB'
        assert not image.info
        assert image.getpixel((450, 450)) == (0, 0, 0)
        assert image.getpixel((320, 320)) == (255, 255, 255)
        assert not image.getexif()
