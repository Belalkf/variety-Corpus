#!/bin/sh
# Copy the existing VFR video and signal with audio as the first stream.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
output=${1:-"$root/samples/extended/vfr-audio-first.mp4"}
if [ -e "$output" ] || [ -L "$output" ]; then
  printf '%s\n' 'Choose a new output path; the existing file was not changed.' >&2
  exit 1
fi
if diagnostics=$(ffmpeg -nostdin -v error -i "$root/samples/extended/vfr-impulse-audio.mp4" \
  -map 0:a:0 -map 0:v:0 -c copy -map_metadata -1 -movflags +faststart -n \
  "$output" 2>&1); then
  if [ -n "$diagnostics" ] || [ ! -f "$output" ]; then
    printf '%s\n' 'FFmpeg reported an error; inspect the output before retrying.' >&2
    exit 1
  fi
else
  printf '%s\n' "$diagnostics" >&2
  exit 1
fi
