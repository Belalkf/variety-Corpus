#!/bin/sh
# Copy the synthetic transport stream into MP4 with audio first.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
. "$root/recipes/ffmpeg-safe-output.sh"
output=${1:-"$root/samples/extended/transport-audio-first.mp4"}
run_new_ffmpeg "$output" -i "$root/samples/ambiguous-ts/video.ts" \
  -map 0:a:0 -map 0:v:0 -c copy -map_metadata -1 -movflags +faststart
