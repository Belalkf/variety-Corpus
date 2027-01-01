"""Check the silent natural-footage excerpt and its disclosure."""
import json
import hashlib
import importlib.util
from io import BytesIO
from pathlib import Path
import shutil
import subprocess
from types import SimpleNamespace
import unittest
from unittest.mock import patch


ROOT = Path(__file__).parent
VIDEO = ROOT / 'samples/extended/usgs-caddisflies-silent.mp4'


class RecipeSafetyTests(unittest.TestCase):
    def test_existing_output_and_zero_exit_error_are_refused(self):
        spec = importlib.util.spec_from_file_location('usgs_recipe', ROOT / 'recipes/usgs-caddisflies.py')
        recipe = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(recipe)
        with patch.object(Path, 'exists', return_value=True), patch.object(recipe.subprocess, 'run') as run:
            with self.assertRaisesRegex(SystemExit, 'new output path'):
                recipe.main('source.mp4', 'existing.mp4')
            run.assert_not_called()
        with patch.object(Path, 'exists', return_value=False), patch.object(Path, 'is_symlink', return_value=False), \
             patch.object(Path, 'open', return_value=BytesIO(b'source')), \
             patch.object(recipe, 'SOURCE_SHA256', hashlib.sha256(b'source').hexdigest()), \
             patch.object(recipe.subprocess, 'run', return_value=SimpleNamespace(stderr='existing output')):
            with self.assertRaisesRegex(SystemExit, 'FFmpeg reported an error'):
                recipe.main('source.mp4', 'raced.mp4')


@unittest.skipUnless(shutil.which('ffprobe') and shutil.which('ffmpeg'), 'Install FFmpeg tools to inspect video.')
class UsgsVideoTests(unittest.TestCase):
    def test_video_only_frames_timing_and_metadata(self):
        raw = subprocess.check_output([
            'ffprobe', '-v', 'error', '-show_streams', '-show_format', '-show_frames',
            '-show_entries', 'stream=codec_name,codec_type,width,height,avg_frame_rate:'
            'frame=best_effort_timestamp_time:format=duration:format_tags', '-of', 'json', str(VIDEO),
        ], timeout=30)
        data = json.loads(raw)
        self.assertEqual(len(data['streams']), 1)
        stream = data['streams'][0]
        self.assertEqual((stream['codec_type'], stream['codec_name'], stream['width'], stream['height']),
                         ('video', 'h264', 1020, 720))
        self.assertEqual(stream['avg_frame_rate'], '30000/1001')
        times = [float(frame['best_effort_timestamp_time']) for frame in data['frames']]
        self.assertEqual(len(times), 360)
        self.assertAlmostEqual(float(data['format']['duration']), 12.012, places=3)
        self.assertTrue(all(abs(time - index * 1001 / 30000) < 0.000002
                            for index, time in enumerate(times)))
        self.assertLessEqual(set(data['format'].get('tags', {})),
                             {'major_brand', 'minor_version', 'compatible_brands', 'encoder'})
        subprocess.run(['ffmpeg', '-v', 'error', '-i', str(VIDEO), '-f', 'null', '-'],
                       check=True, timeout=30, stdout=subprocess.DEVNULL)

    def test_notice_discloses_source_and_edits(self):
        notice = (ROOT / 'notices/usgs-caddisflies.md').read_text(encoding='utf-8')
        for value in ('usgs.gov/media/videos/caddisflies-artificial-stream', 'silent',
                      'crops 260 pixels', 're-encodes', 'does not imply USGS endorsement'):
            self.assertIn(value, notice)


if __name__ == '__main__':
    unittest.main()
