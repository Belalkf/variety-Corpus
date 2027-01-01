# Review a video with several tracks

Open [the nine-second test video](samplefiles-combined-multitrack.mkv) in a player that lets you choose audio and subtitle tracks. It contains a generated moving pattern and two non-musical tones, not speech. You may need to turn subtitles on and select each track in the player's menu; the default track alone cannot show whether all tracks survived.

| Track | What to check |
| --- | --- |
| Picture | One moving H.264 test pattern. |
| English audio | One mono AAC track labelled English; a 440 Hz tone. |
| Spanish audio | A different mono AAC track labelled Spanish; a higher, 660 Hz tone. |
| English subtitles | Two English cues, beginning around 1 and 5 seconds. |
| Spanish subtitles | Two Spanish cues at the same times. |

## Check a Treaner result

1. Keep the original and choose a separate destination. Review the proposed operation and its warnings.
2. The tested video-compression source refuses this combination because a copy would lose extra tracks. A clear refusal and no output is the expected result for that version. This guide does not claim that the installed app was tested.
3. If a future version offers a copy while promising to preserve tracks, reopen it in a player with track selection. Switch through both audio tracks and both subtitle tracks; check the picture, their languages and the two cue times. Compare the sound and picture timing with the original. A playable default track does not prove that the others survived.
4. Check the original is unchanged. If a track, its language, a cue or synchronization is missing or changed, do not treat the copy as verified.

The [source and rights notice](../../notices/samplefiles-combined-multitrack.md) identifies the public CC0 fixture and its limited content review. Player support varies; a player that cannot select tracks cannot complete this review.
