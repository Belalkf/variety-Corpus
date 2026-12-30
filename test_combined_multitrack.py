"""Keep the combined audio/subtitle sample useful as a track-loss control."""
from array import array
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

SOURCE = Path(__file__).parent / 'samples/extended/samplefiles-combined-multitrack.mkv'


class CombinedMultitrackTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('ffprobe'), 'Install ffprobe to inspect streams.')
    def test_video_audio_and_subtitle_streams(self):
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_chapters',
                                       '-of', 'json', str(SOURCE)], timeout=15)
        result = json.loads(raw)
        streams = result['streams']
        self.assertEqual([(s['codec_type'], s['codec_name']) for s in streams],
                         [('video', 'h264'), ('audio', 'aac'), ('audio', 'aac'),
                          ('subtitle', 'subrip'), ('subtitle', 'subrip')])
        self.assertEqual([s['tags']['language'] for s in streams[1:]], ['eng', 'spa', 'eng', 'spa'])
        self.assertEqual(result['chapters'], [])
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 's', '-show_packets',
                                       '-show_entries', 'packet=stream_index,pts_time,duration_time',
                                       '-of', 'json', str(SOURCE)], timeout=15)
        packets = json.loads(raw)['packets']
        for stream in (3, 4):
            self.assertEqual([(p['pts_time'], p['duration_time']) for p in packets if p['stream_index'] == stream],
                             [('1.000000', '3.000000'), ('5.000000', '4.000000')])

    @unittest.skipUnless(shutil.which('ffmpeg'), 'Install ffmpeg to inspect track contents.')
    def test_two_distinct_tones_and_subtitles(self):
        for index, expected in ((0, 220), (1, 330)):
            raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', '1', '-i', str(SOURCE),
                                           '-map', f'0:a:{index}', '-t', '0.25', '-f', 's16le', '-'], timeout=15)
            samples = array('h'); samples.frombytes(raw)
            if sys.byteorder != 'little': samples.byteswap()
            self.assertEqual(len(samples), 12000)
            crossings = sum((a < 0 <= b) or (a >= 0 > b) for a, b in zip(samples, samples[1:]))
            self.assertLessEqual(abs(crossings - expected), 3)
        subtitles=[]
        for index in (0, 1):
            raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(SOURCE), '-map',
                                           f'0:s:{index}', '-f', 'srt', '-'], timeout=15)
            subtitles.append(raw.decode('utf-8'))
        self.assertIn('English subtitle', subtitles[0])
        self.assertIn('subtítulo en español', subtitles[1])


if __name__ == '__main__':
    unittest.main()
