"""Check the fictional TIFF's structure and 16-bit samples with independent tools."""
from pathlib import Path
from shutil import which
import struct
import subprocess
import unittest
from PIL import Image

IMAGE = Path(__file__).parent / 'samples/extended/rgb16-precision-chart.tiff'


def test_tiff_has_only_expected_nonprivate_tags():
    with Image.open(IMAGE) as image:
        assert image.size == (64, 48) and image.n_frames == 1
        assert image.tag_v2[258] == (16, 16, 16)
        assert image.tag_v2[259] == 8 and image.tag_v2[317] == 2
        assert set(image.tag_v2) == {256, 257, 258, 259, 262, 266, 273, 274, 277, 278, 279, 284, 297, 317, 318, 319}


@unittest.skipUnless(which('ffmpeg'), 'FFmpeg is needed for independent 16-bit TIFF decoding')
def test_all_16_bit_values_match_the_pattern():
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(IMAGE), '-f', 'rawvideo',
                                   '-pix_fmt', 'rgb48be', '-frames:v', '1', 'pipe:1'], timeout=20)
    assert len(raw) == 64 * 48 * 6
    for y in range(48):
        for x in range(64):
            expected = ((x * 1003 + y * 17) % 65536,
                        (x * 313 + y * 997 + 1) % 65536,
                        (x * 73 + y * 557 + 257) % 65536)
            assert struct.unpack_from('>HHH', raw, (y * 64 + x) * 6) == expected
