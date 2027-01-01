# Phone-style MP4 metadata review

Open [the test video](vfr-phone-metadata.mp4). It uses a synthetic moving pattern and a non-musical stereo signal. Its location and date are fictional test values, not a person's data.

Check that the video has variable frame timing, a 90° display rotation, audio and container location `+00.0000+000.0000/`. Both streams have the fictional creation time `2020-01-02T03:04:05Z`. The underlying encoded audio/video packets and times match `vfr-impulse-audio.mp4`.

In Treaner's MP4 container metadata cleanup, review the proposed copy and save it to a separate folder. On the tested source branch with supported ExifTool available, the checked container location is removed and the stream descriptions and packets remain the same. Without ExifTool, the tested FFmpeg path warns and safely refuses this file when stream dates would change. The original must stay unchanged.

This action deliberately retains stream metadata, including stream creation dates. It is not a complete privacy scrub. Reopen the result and check the warning and report before sharing a real file.
