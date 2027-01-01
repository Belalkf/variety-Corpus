# Synthetic fast variable-rate video

`extended/synthetic-fast-vfr` is a silent synthetic derivative of [`extended/synthetic-120fps`](synthetic-120fps.md), itself derived from a CC0 SampleFiles.com test pattern. It is not natural high-speed footage, and the frame-rate label in the source picture does not describe this derivative. This derivative is dedicated to [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Its SHA-256 is `d69d895e2afb4701baae4ab0d75436892f7002e8f8db1aadc763976e90a97ede`; the input SHA-256 is `23b755556b807687e037310ad4a1b46b9ac5e2f48a438ab001b0e469beaec95c`.

FFmpeg 8.0 generated the 360-frame clip using `ffmpeg -i samples/extended/synthetic-120fps.mp4 -vf 'fps=480,select=lt(mod(n\,4)\,2)' -fps_mode vfr -enc_time_base 1:480 -an -c:v libx264 -threads 2 -qp 0 -n output.mp4`. Choose a new output path; encoder versions can change the bytes. The time gaps alternate between approximately 2.083 and 6.25 ms. FFprobe showed generic format and stream tags.

Treaner source branch `5e9e26723` saved a smaller copy with all 360 decoded picture timestamps unchanged; regression `1602932f3` checks the same case. This source work is not yet on Treaner main. Installed-app, physical high-speed camera and player compatibility remain unverified.
