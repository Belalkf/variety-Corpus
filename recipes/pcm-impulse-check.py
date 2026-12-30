"""Make non-musical 24-bit PCM signals and a metadata-bearing counterpart."""
from pathlib import Path
import struct
import wave

root = Path(__file__).resolve().parents[1] / 'samples/extended'
plain = root / 'pcm-impulse-check.wav'
metadata = root / 'pcm-impulse-metadata.wav'
frames = bytearray()
for i in range(96000):
    value = 0 if i < 24000 or i >= 72000 else ((i - 24000) % 6000 - 3000) * 256
    if i == 48000:
        value = 8000000
    for sample in (value, -value):
        frames.extend(sample.to_bytes(3, 'little', signed=True))
with wave.open(str(plain), 'wb') as sound:
    sound.setnchannels(2)
    sound.setsampwidth(3)
    sound.setframerate(48000)
    sound.writeframes(frames)
raw = bytearray(plain.read_bytes())
title = b'Fictional test signal\0'
item = b'INAM' + struct.pack('<I', len(title)) + title + (b'\0' if len(title) % 2 else b'')
chunk = b'INFO' + item
raw += b'LIST' + struct.pack('<I', len(chunk)) + chunk
raw[4:8] = struct.pack('<I', len(raw) - 8)
metadata.write_bytes(raw)
