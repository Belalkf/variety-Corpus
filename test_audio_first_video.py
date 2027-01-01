"""Check that audio-first remuxing keeps both synthetic streams usable."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Install FFmpeg tools to inspect the fixture.')
class AudioFirstVideoTests(unittest.TestCase):
    def test_remux_keeps_decoded_audio_and_video(self):
        root = Path(__file__).parent / 'samples'
        original = root / 'ambiguous-ts/video.ts'
        reordered = root / 'extended/transport-audio-first.mp4'
        def streams(path):
            raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
                'stream=codec_type,codec_name,start_time', '-of', 'json', str(path)], timeout=20)
            return json.loads(raw)['streams']
        before, after = streams(original), streams(reordered)
        self.assertEqual([(s['codec_type'], s['codec_name']) for s in after], [('audio', 'aac'), ('video', 'h264')])
        offset_before = float(before[0]['start_time']) - float(before[1]['start_time'])
        offset_after = float(after[1]['start_time']) - float(after[0]['start_time'])
        self.assertLess(abs(offset_before - offset_after), 0.001)
        def decode(path, stream, fmt):
            return subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path),
                                            '-map', stream, '-f', fmt, '-'], timeout=30)
        def frame_hashes(path):
            data = decode(path, '0:v:0', 'framemd5').decode('ascii')
            return [line.split(',')[-1].strip() for line in data.splitlines() if not line.startswith('#')]
        frames = frame_hashes(original)
        self.assertEqual(len(frames), 20)
        self.assertEqual(frame_hashes(reordered), frames)
        audio = decode(original, '0:a:0', 's16le')
        self.assertTrue(any(audio))
        self.assertEqual(decode(reordered, '0:a:0', 's16le'), audio)


if __name__ == '__main__':
    unittest.main()
