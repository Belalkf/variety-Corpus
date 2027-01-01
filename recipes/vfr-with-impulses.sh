#!/bin/sh
# Combine the corpus VFR pattern with its non-musical PCM test signal.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
. "$root/recipes/ffmpeg-safe-output.sh"
output=${1:-"$root/samples/extended/vfr-impulse-audio.mp4"}
run_new_ffmpeg "$output" -i "$root/samples/extended/variable-frame-rate.mp4" \
  -stream_loop -1 -i "$root/samples/extended/pcm-impulse-check.wav" \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 128k -t 9 \
  -map_metadata -1 -movflags +faststart
