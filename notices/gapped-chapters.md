# Gapped chapter metadata

`extended/gapped-chapters-metadata` is original fictional FFmetadata, dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). It defines a long Arabic title, a chapter comment and a one-second gap between two chapters. It contains no video or sound.

For a reusable video test, combine it with the synthetic CC0 [`containers-and-config/loremfile-three-chapters`](loremfile-video-chapters.md) using FFmpeg: `ffmpeg -i samples/containers-and-config/loremfile-three-chapters.mkv -f ffmetadata -i samples/extended/gapped-chapters.ffmeta -map 0 -c copy -map_metadata 1 -map_chapters 1 -n output.mkv`. Choose a new output path and keep the original.

In a local FFmpeg 8.0 MP4 remux, the first chapter ended at 2 rather than 1 second and its comment disappeared. This is one observed route, not a universal statement about MP4 or player behavior. Treaner source refused the separately tested chaptered input; installed-app behavior remains unchecked.
