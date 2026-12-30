"""Keep the PCM data equal while the second file adds a RIFF INFO chunk."""
from pathlib import Path
import struct
import unittest
import wave


class PcmImpulseFixtures(unittest.TestCase):
    def test_metadata_variant_keeps_the_same_pcm(self):
        root = Path(__file__).parent / 'samples/extended'
        plain = root / 'pcm-impulse-check.wav'
        tagged = root / 'pcm-impulse-metadata.wav'
        with wave.open(str(plain), 'rb') as a, wave.open(str(tagged), 'rb') as b:
            self.assertEqual((a.getnchannels(), a.getsampwidth(), a.getframerate(), a.getnframes()), (2, 3, 48000, 96000))
            self.assertEqual(a.getparams(), b.getparams())
            self.assertEqual(a.readframes(a.getnframes()), b.readframes(b.getnframes()))
        raw = tagged.read_bytes()
        self.assertEqual(struct.unpack('<I', raw[4:8])[0], len(raw) - 8)
        self.assertIn(b'LIST', raw)
        self.assertIn(b'Fictional test signal', raw)
        self.assertNotIn(b'LIST', plain.read_bytes())


if __name__ == '__main__':
    unittest.main()
