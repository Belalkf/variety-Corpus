"""Make non-musical 24-bit PCM signals and a metadata-bearing counterpart."""
import argparse
import io
from pathlib import Path
import struct
import wave

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Existing folder for two new WAV files')
root = parser.parse_args().output_dir
if not root.is_dir():
    parser.error('The output folder must already exist.')
plain = root / 'pcm-impulse-check.wav'
metadata = root / 'pcm-impulse-metadata.wav'
if any(path.exists() or path.is_symlink() for path in (plain, metadata)):
    parser.error('Choose a folder without the output files.')
frames = bytearray()
for i in range(96000):
    value = 0 if i < 24000 or i >= 72000 else ((i - 24000) % 6000 - 3000) * 256
    if i == 48000:
        value = 8000000
    for sample in (value, -value):
        frames.extend(sample.to_bytes(3, 'little', signed=True))
buffer = io.BytesIO()
with wave.open(buffer, 'wb') as sound:
    sound.setnchannels(2)
    sound.setsampwidth(3)
    sound.setframerate(48000)
    sound.writeframes(frames)
raw = bytearray(buffer.getvalue())
title = b'Fictional test signal\0'
item = b'INAM' + struct.pack('<I', len(title)) + title + (b'\0' if len(title) % 2 else b'')
chunk = b'INFO' + item
raw += b'LIST' + struct.pack('<I', len(chunk)) + chunk
raw[4:8] = struct.pack('<I', len(raw) - 8)
for path, data in ((plain, buffer.getvalue()), (metadata, raw)):
    with path.open('xb') as output:
        output.write(data)
