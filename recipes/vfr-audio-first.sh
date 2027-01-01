#!/bin/sh
# Copy the existing VFR video and signal with audio as the first stream.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
ffmpeg -nostdin -v error -i "$root/samples/extended/vfr-impulse-audio.mp4" \
  -map 0:a:0 -map 0:v:0 -c copy -map_metadata -1 -movflags +faststart -n \
  "$root/samples/extended/vfr-audio-first.mp4"
