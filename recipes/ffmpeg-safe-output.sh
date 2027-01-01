#!/bin/sh
# Run a recipe only for a new file, and catch FFmpeg's zero-exit errors.
run_new_ffmpeg() {
  output=$1
  shift
  if [ -e "$output" ] || [ -L "$output" ]; then
    printf '%s\n' 'Choose a new output path; the existing file was not changed.' >&2
    return 1
  fi
  if diagnostics=$(ffmpeg -nostdin -v error "$@" -n "$output" 2>&1); then
    if [ -n "$diagnostics" ] || [ ! -f "$output" ]; then
      printf '%s\n' 'FFmpeg reported an error; inspect the output before retrying.' >&2
      return 1
    fi
  else
    printf '%s\n' "$diagnostics" >&2
    return 1
  fi
}
