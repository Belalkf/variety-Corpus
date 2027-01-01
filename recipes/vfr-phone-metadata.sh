#!/bin/sh
# Add fictional phone-style metadata to the existing synthetic VFR video.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
. "$root/recipes/ffmpeg-safe-output.sh"
output=${1:-"$root/samples/extended/vfr-phone-metadata.mp4"}
run_new_ffmpeg "$output" -display_rotation:v:0 90 -i "$root/samples/extended/vfr-impulse-audio.mp4" \
  -map 0 -c copy -map_metadata -1 -metadata 'creation_time=2020-01-02T03:04:05Z' \
  -metadata 'location=+00.0000+000.0000/' -movflags +faststart
