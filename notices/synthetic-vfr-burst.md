# Synthetic video with a fast burst

`extended/synthetic-vfr-burst` is a silent synthetic derivative of [`extended/synthetic-120fps`](synthetic-120fps.md), itself derived from a CC0 SampleFiles.com test pattern. It is not natural high-speed footage, and the source picture's rate label does not describe this derivative. This derivative is dedicated to [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Its SHA-256 is `f7e965e2c98f248874ee4ca3e2799628570c747882b41b8eb2fcd22a4ed0dffe`; the input SHA-256 is `23b755556b807687e037310ad4a1b46b9ac5e2f48a438ab001b0e469beaec95c`.

FFmpeg 8.0 generated the 38-frame clip using `ffmpeg -i samples/extended/synthetic-120fps.mp4 -vf 'fps=480,select=lt(n\,24)+not(mod(n\,48))' -fps_mode vfr -enc_time_base 1:480 -an -c:v libx264 -threads 2 -qp 0 -n output.mp4`. Choose a new output path; encoder versions can change the bytes. Its average is about 27 fps, but its frame intervals range from about 2 ms to 100 ms. FFprobe showed generic format and stream tags.

Treaner source branch `c37e880e5` saved a smaller copy after retrying without B-frames, with all 38 decoded timestamps unchanged; an injected dropped frame was refused and Stop left no output. Treaner Tools source worker also saved and reopened the copy. This source work is not yet on Treaner main. Installed-app, physical high-speed camera and player compatibility remain unverified.
