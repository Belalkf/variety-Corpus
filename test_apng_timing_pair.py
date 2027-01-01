"""Keep the APNG timing pair distinct while preserving its image content."""
from pathlib import Path
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import zlib

try:
    from PIL import Image, ImageChops
except ImportError:
    Image = None


def chunks(path):
    data = path.read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    result, offset = [], 8
    while offset < len(data):
        length = struct.unpack_from('>I', data, offset)[0]
        kind = data[offset + 4:offset + 8]
        end = offset + 8 + length
        payload = data[offset + 8:end]
        assert struct.unpack_from('>I', data, end)[0] == zlib.crc32(kind + payload) & 0xffffffff
        result.append((kind, payload))
        offset = end + 4
    assert offset == len(data)
    return result


@unittest.skipUnless(Image, 'Install Pillow to inspect APNG frames.')
class ApngTimingTests(unittest.TestCase):
    def test_profile_recipe_preserves_existing_outputs(self):
        root = Path(__file__).parent
        names = ('animated-alpha.png', 'animated-alpha-timing-changed.png', 'srgb-field-chart.jpg')
        outputs = ('animated-alpha-icc.png', 'animated-alpha-icc-timing-changed.png')
        with TemporaryDirectory(prefix='apng-recipe-') as raw:
            isolated = Path(raw)
            recipe = isolated / 'recipes/apng-icc-timing-pair.py'
            recipe.parent.mkdir()
            shutil.copyfile(root / 'recipes/apng-icc-timing-pair.py', recipe)
            images = isolated / 'samples/extended'
            images.mkdir(parents=True)
            for name in names:
                shutil.copyfile(root / 'samples/extended' / name, images / name)
            destination = isolated / 'output'
            destination.mkdir()
            missing = subprocess.run([sys.executable, str(recipe)], capture_output=True, timeout=15)
            self.assertNotEqual(missing.returncode, 0)
            for name in outputs:
                with self.subTest(existing=name):
                    existing = destination / name
                    existing.write_bytes(b'keep this file')
                    result = subprocess.run([sys.executable, str(recipe), str(destination)], capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(existing.read_bytes(), b'keep this file')
                    self.assertEqual(list(destination.iterdir()), [existing])
                    existing.unlink()
            link = destination / outputs[0]
            link.symlink_to(destination / 'missing-target')
            result = subprocess.run([sys.executable, str(recipe), str(destination)], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertTrue(link.is_symlink())
            self.assertFalse((destination / outputs[1]).exists())
            link.unlink()
            result = subprocess.run([sys.executable, str(recipe), str(destination)], capture_output=True, timeout=15)
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
            for name in outputs:
                self.assertEqual((destination / name).read_bytes(), (root / 'samples/extended' / name).read_bytes())

    def test_only_second_frame_delay_changes(self):
        root = Path(__file__).parent / 'samples/extended'
        before, after = root / 'animated-alpha.png', root / 'animated-alpha-timing-changed.png'
        left, right = chunks(before), chunks(after)
        self.assertEqual(len(left), len(right))
        changed = [(a, b) for a, b in zip(left, right) if a != b]
        self.assertEqual(len(changed), 1)
        (kind, a), (_, b) = changed[0]
        self.assertEqual(kind, b'fcTL')
        self.assertEqual(a[:20] + a[22:], b[:20] + b[22:])
        self.assertEqual((struct.unpack_from('>H', a, 20)[0], struct.unpack_from('>H', b, 20)[0]), (9, 45))
        with Image.open(before) as first, Image.open(after) as second:
            self.assertEqual((first.n_frames, second.n_frames), (2, 2))
            durations = [[], []]
            for i in range(2):
                first.seek(i); second.seek(i)
                durations[0].append(first.info['duration'])
                durations[1].append(second.info['duration'])
                with ImageChops.difference(first.convert('RGBA'), second.convert('RGBA')) as diff:
                    self.assertIsNone(diff.getbbox(alpha_only=False))
            self.assertEqual(durations, [[120.0, 180.0], [120.0, 900.0]])


    def test_profiled_pair_keeps_pixels_profile_and_changes_delay(self):
        root = Path(__file__).parent / 'samples/extended'
        before, after = root / 'animated-alpha-icc.png', root / 'animated-alpha-icc-timing-changed.png'
        left, right = chunks(before), chunks(after)
        changed = [(a, b) for a, b in zip(left, right) if a != b]
        self.assertEqual(len(left), len(right))
        self.assertEqual(len(changed), 1)
        (kind, a), (_, b) = changed[0]
        self.assertEqual(kind, b'fcTL')
        self.assertEqual(a[:20] + a[22:], b[:20] + b[22:])
        self.assertEqual((struct.unpack_from('>H', a, 20)[0], struct.unpack_from('>H', b, 20)[0]), (9, 45))
        with Image.open(root / 'srgb-field-chart.jpg') as chart, Image.open(before) as one, Image.open(after) as two:
            self.assertEqual(one.info['icc_profile'], chart.info['icc_profile'])
            self.assertEqual(two.info['icc_profile'], chart.info['icc_profile'])
            self.assertEqual((one.n_frames, two.n_frames), (2, 2))
            for i, times in enumerate(((120, 120), (180, 900))):
                one.seek(i); two.seek(i)
                self.assertEqual((one.info['duration'], two.info['duration']), times)
                with ImageChops.difference(one.convert('RGBA'), two.convert('RGBA')) as diff:
                    self.assertIsNone(diff.getbbox(alpha_only=False))

    def test_poster_is_not_an_animation_frame(self):
        root = Path(__file__).parent / 'samples/extended'
        poster = root / 'animated-alpha-poster.png'
        kinds = [kind for kind, _ in chunks(poster)]
        self.assertEqual(kinds, [b'IHDR', b'acTL', b'IDAT', b'fcTL', b'fdAT', b'fcTL', b'fdAT', b'IEND'])
        with Image.open(poster) as image:
            self.assertTrue(image.info.get('default_image'))
            self.assertEqual((image.n_frames, image.info['loop']), (3, 2))
            self.assertNotIn('duration', image.info)
            image.seek(1); self.assertEqual(image.info['duration'], 120.0)
            image.seek(2); self.assertEqual(image.info['duration'], 180.0)


    def test_single_frame_apng_is_not_a_static_png(self):
        root = Path(__file__).parent / 'samples/extended'
        single = root / 'animated-alpha-single-frame.png'
        kinds = [kind for kind, _ in chunks(single)]
        self.assertIn(b'acTL', kinds)
        self.assertIn(b'fcTL', kinds)
        with Image.open(single) as image:
            self.assertEqual(image.get_format_mimetype(), 'image/apng')
            self.assertEqual((image.n_frames, image.info['loop'], image.info['duration']), (1, 3, 100.0))


    def test_single_frame_loop_pair_changes_only_animation_control(self):
        root = Path(__file__).parent / 'samples/extended'
        before, after = root / 'animated-alpha-single-frame.png', root / 'animated-alpha-single-infinite.png'
        left, right = chunks(before), chunks(after)
        changed = [(a, b) for a, b in zip(left, right) if a != b]
        self.assertEqual(len(left), len(right))
        self.assertEqual(len(changed), 1)
        (kind, a), (_, b) = changed[0]
        self.assertEqual(kind, b'acTL')
        self.assertEqual(struct.unpack('>II', a), (1, 3))
        self.assertEqual(struct.unpack('>II', b), (1, 0))
        with Image.open(before) as first, Image.open(after) as second:
            self.assertEqual((first.info['duration'], second.info['duration']), (100.0, 100.0))
            with ImageChops.difference(first.convert('RGBA'), second.convert('RGBA')) as diff:
                self.assertIsNone(diff.getbbox(alpha_only=False))


if __name__ == '__main__':
    unittest.main()
