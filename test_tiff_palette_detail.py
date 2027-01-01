"""Check the fictional indexed TIFF palette, pixels and nonprivate tags."""
from pathlib import Path
from PIL import Image

IMAGE = Path(__file__).parent / 'samples/extended/tiff-palette-detail.tiff'


def test_palette_detail_and_pixel_indices():
    with Image.open(IMAGE) as image:
        assert image.size == (16, 12) and image.mode == 'P' and image.n_frames == 1
        assert image.tag_v2[258] == (8,) and image.tag_v2[262] == 3
        assert set(image.tag_v2) == {256, 257, 258, 259, 262, 273, 278, 279, 284, 320}
        palette = image.tag_v2[320]
        assert len(palette) == 768 and palette[0] == 0x1234
        assert image.tobytes() == bytes((x // 4 + y // 4) % 3 for y in range(12) for x in range(16))
