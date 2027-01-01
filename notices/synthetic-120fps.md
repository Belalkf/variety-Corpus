# Synthetic 120 fps video

`extended/synthetic-120fps` is a silent, 1.5-second synthetic video derived from the [CC0 SampleFiles variable-frame-rate sample](samplefiles-vfr-cc0.md). Frames were duplicated with FFmpeg; this is not naturally recorded high-speed footage. The rate label visible in the source picture describes its original pattern, not this derivative's measured rate.

The original corpus input is `extended/variable-frame-rate`, SHA-256 `2a00c08c92ac17e616268ede0f260c9ec6de1d8672486e593fc0d3c400d107ac`. Recipe: `ffmpeg -i samples/extended/variable-frame-rate.mp4 -t 1.5 -vf fps=120,scale=320:180 -an -c:v libx264 -threads 2 -qp 0 -n output.mp4`. Choose a new destination.

FFprobe found 180 video frames at 120/1 fps; examined format and stream tags contained only generic software and container metadata. Treaner source commit `dea214ba7` saved a smaller copy with the same 180 timestamps and left the input unchanged; an injected dropped-frame result was refused. Installed-app and real-camera behavior remain unverified.
