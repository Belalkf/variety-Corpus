#!/bin/sh
# Render the checked BEA PDF page to a new PNG; Poppler 26.11.0 made the retained sample.
set -eu
[ "$#" -eq 2 ] || { echo 'Usage: bea-gdp-2019-ocr-page.sh source.pdf output-prefix' >&2; exit 2; }
actual=$(shasum -a 256 "$1" | cut -d ' ' -f 1)
[ "$actual" = '403c4057dd98e416c01564be378656fab6c86c3705de89be26a9bf42e8d0b30e' ] || { echo 'Source hash differs.' >&2; exit 2; }
# Open once with noclobber, then stream to the opened descriptor. This also
# refuses dangling symlinks and avoids reopening the path after the check.
set -C
exec 3> "$2.png"
pdftoppm -f 7 -l 7 -r 100 -singlefile -png "$1" >&3
