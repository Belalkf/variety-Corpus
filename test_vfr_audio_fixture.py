"""Keep the controlled VFR plus non-musical audio case useful for sync tests."""
import array
import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which('ffprobe') and shutil.which('ffmpeg'), 'Install FFmpeg tools to inspect the fixture.')
class VfrAudioTests(unittest.TestCase):
    def test_video_timing_matches_silent_source_and_audio_is_present(self):
        root = Path(__file__).parent / 'samples/extended'
        def times(path):
            raw = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_frames', '-show_entries', 'frame=best_effort_timestamp_time', '-of', 'json', str(path)], timeout=30)
            return [frame['best_effort_timestamp_time'] for frame in json.loads(raw)['frames']]
        combined = root / 'vfr-impulse-audio.mp4'
        expected = times(root / 'variable-frame-rate.mp4')
        self.assertEqual(len(expected), 315)
        self.assertEqual(times(combined), expected)
        stream = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name,channels,sample_rate', '-of', 'json', str(combined)], timeout=20))['streams']
        self.assertEqual([(s['codec_name'], s['channels'], s['sample_rate']) for s in stream], [('aac', 2, '48000')])
        pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(combined), '-map', '0:a:0', '-f', 's16le', '-'], timeout=30)
        values = array.array('h'); values.frombytes(pcm)
        left, right = values[::2], values[1::2]
        self.assertGreater(max(map(abs, left)), 100)
        self.assertGreater(max(map(abs, right)), 100)
        self.assertLess(sum(a * b for a, b in zip(left, right)), 0)

    def test_audio_first_keeps_packet_bytes_and_times(self):
        root = Path(__file__).parent / 'samples/extended'
        original = root / 'vfr-impulse-audio.mp4'
        reordered = root / 'vfr-audio-first.mp4'
        raw = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type',
                                       '-of', 'json', str(reordered)], timeout=20)
        self.assertEqual([stream['codec_type'] for stream in json.loads(raw)['streams']], ['audio', 'video'])
        for selector, expected_count in [('a:0', 423), ('v:0', 315)]:
            with self.subTest(stream=selector):
                def packets(path):
                    raw = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', selector,
                        '-show_packets', '-show_entries', 'packet=pts_time,dts_time,duration_time,size,data_hash',
                        '-show_data_hash', 'sha256', '-of', 'json', str(path)], timeout=30)
                    return json.loads(raw)['packets']
                expected = packets(original)
                self.assertEqual(len(expected), expected_count)
                self.assertEqual(packets(reordered), expected)


if __name__ == '__main__':
    unittest.main()
