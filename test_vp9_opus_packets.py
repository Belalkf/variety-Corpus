"""Check every Opus packet in the existing synthetic VP9/WebM sample."""
import ctypes
import ctypes.util
import json
from pathlib import Path
import shutil
import subprocess
import unittest


def opus_library():
    found = ctypes.util.find_library('opus')
    homebrew = Path('/opt/homebrew/lib/libopus.0.dylib')
    return found or (str(homebrew) if homebrew.is_file() else None)


LIBOPUS = opus_library()


@unittest.skipUnless(shutil.which('ffprobe') and LIBOPUS, 'Install FFprobe and libopus to check these packets.')
class Vp9OpusPacketTests(unittest.TestCase):
    def test_every_packet_decodes_and_bad_packet_is_rejected(self):
        opus = ctypes.CDLL(LIBOPUS)
        opus.opus_decoder_create.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int)]
        opus.opus_decoder_create.restype = ctypes.c_void_p
        opus.opus_decoder_destroy.argtypes = [ctypes.c_void_p]
        opus.opus_packet_get_nb_samples.argtypes = [ctypes.POINTER(ctypes.c_ubyte), ctypes.c_int, ctypes.c_int]
        opus.opus_packet_get_nb_samples.restype = ctypes.c_int
        opus.opus_decode.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_ubyte), ctypes.c_int,
                                    ctypes.POINTER(ctypes.c_int16), ctypes.c_int, ctypes.c_int]
        opus.opus_decode.restype = ctypes.c_int
        path = Path(__file__).parent / 'samples/extended/vp9.webm'
        result = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_packets',
            '-show_data', '-show_entries', 'packet=data,size', '-of', 'json', str(path)],
            check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
        packets = json.loads(result.stdout)['packets']
        self.assertEqual(len(packets), 101)
        invalid = (ctypes.c_ubyte * 1).from_buffer_copy(b'\x03')
        self.assertLess(opus.opus_packet_get_nb_samples(invalid, 1, 48000), 0)
        error = ctypes.c_int()
        decoder = opus.opus_decoder_create(48000, 1, ctypes.byref(error))
        self.assertTrue(decoder)
        total = 0
        try:
            self.assertEqual(error.value, 0)
            for index, item in enumerate(packets):
                with self.subTest(packet=index):
                    raw = b''.join(bytes.fromhex(line[10:49]) for line in item['data'].splitlines() if line)
                    self.assertEqual(len(raw), int(item['size']))
                    packet = (ctypes.c_ubyte * len(raw)).from_buffer_copy(raw)
                    expected = opus.opus_packet_get_nb_samples(packet, len(raw), 48000)
                    self.assertGreater(expected, 0)
                    pcm = (ctypes.c_int16 * 5760)()
                    decoded = opus.opus_decode(decoder, packet, len(raw), pcm, 5760, 0)
                    self.assertEqual(decoded, expected)
                    total += decoded
        finally:
            opus.opus_decoder_destroy(decoder)
        self.assertEqual(total, 96960)  # Before container pre-skip and end trimming.


if __name__ == '__main__':
    unittest.main()
