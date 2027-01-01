#!/bin/sh
# Copy the synthetic transport stream into MP4 with audio first.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
ffmpeg -nostdin -v error -i "$root/samples/ambiguous-ts/video.ts" \
  -map 0:a:0 -map 0:v:0 -c copy -map_metadata -1 -movflags +faststart -n \
  "$root/samples/extended/transport-audio-first.mp4"
