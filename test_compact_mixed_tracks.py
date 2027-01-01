"""Check the synthetic compact mixed-codec video against its CC0 source."""
from array import array
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).parent
SOURCE = ROOT / 'samples/extended/samplefiles-combined-multitrack.mkv'
VIDEO = ROOT / 'samples/extended/compact-mixed-codecs.mp4'


def ffmpeg(*args):
    return subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', *map(str, args)], timeout=30)


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Needs FFmpeg and FFprobe.')
class CompactMixedTracksTests(unittest.TestCase):
    def test_tracks_languages_tones_and_subtitles(self):
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
            'stream=codec_type,codec_name,width,height,sample_rate:stream_tags=language',
            '-of', 'json', str(VIDEO)], timeout=15)
        streams = json.loads(raw)['streams']
        self.assertEqual([(s['codec_type'], s['codec_name']) for s in streams],
                         [('video', 'h264'), ('audio', 'mp3'), ('audio', 'alac'),
                          ('subtitle', 'mov_text'), ('subtitle', 'mov_text')])
        self.assertEqual((streams[0]['width'], streams[0]['height']), (640, 360))
        self.assertEqual(streams[2]['sample_rate'], '12000')
        self.assertEqual([s.get('tags', {}).get('language') for s in streams[1:]],
                         ['eng', 'spa', 'eng', 'spa'])
        for number, expected in enumerate((440, 660)):
            def subtitles(path):
                return ffmpeg('-i', path, '-map', f'0:s:{number}', '-f', 'srt', '-')
            self.assertEqual(subtitles(SOURCE), subtitles(VIDEO))
            pcm = ffmpeg('-i', VIDEO, '-map', f'0:a:{number}', '-t', '1', '-ar',
                         '8000', '-ac', '1', '-f', 's16le', '-')
            sound = array('h'); sound.frombytes(pcm)
            if sys.byteorder != 'little': sound.byteswap()
            self.assertGreater(len(sound), 7000)
            crossings = sum((a < 0 <= b) or (a >= 0 > b) for a, b in zip(sound, sound[1:]))
            self.assertAlmostEqual(crossings * 4000 / len(sound), expected, delta=20)


if __name__ == '__main__':
    unittest.main()
