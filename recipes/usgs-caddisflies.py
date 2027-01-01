"""Create the silent, cropped USGS excerpt from the separately obtained original."""
import hashlib
from pathlib import Path
import subprocess
import sys


SOURCE_SHA256 = 'a9afc765d18b0236422471fd3efde8392cf3682cb9db838bc1d9356d3e09b9e3'


def main(source, output):
    target = Path(output)
    if target.exists() or target.is_symlink():
        raise SystemExit('Choose a new output path; the existing file was not changed.')
    digest = hashlib.sha256()
    with Path(source).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    if digest.hexdigest() != SOURCE_SHA256:
        raise SystemExit('The source hash does not match the recorded USGS original.')
    result = subprocess.run([
        'ffmpeg', '-nostdin', '-v', 'error', '-ss', '6', '-i', str(source), '-t', '12',
        '-map', '0:v:0', '-an', '-map_metadata', '-1', '-map_chapters', '-1',
        '-vf', 'crop=1020:720:260:0,setsar=1', '-c:v', 'libx264', '-preset', 'medium',
        '-crf', '17', '-movflags', '+faststart', '-fps_mode', 'passthrough', '-n', str(output),
    ], check=True, timeout=120, capture_output=True, text=True)
    # Some FFmpeg versions print an existing-output error but return zero.
    if result.stderr:
        raise SystemExit('FFmpeg reported an error; inspect the output before retrying.')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Pass the original video path and a new output path.')
    main(sys.argv[1], sys.argv[2])
