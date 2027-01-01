# Delivery: specs, export and hand-off

What each finished file must be, and how it is handed to the owner. Read it at `roles/cut.md` step 1 (to name the versions) and step 8 (to render them), and run its checklist (section 4).

Platform specs change often. The numbers below were checked on the date in Sources. **Before rendering, re-read the platform's own help page today** and use its number where it differs; write the date you checked in the paper edit.

## 1. Targets

The target names are the ones `tools/video-check.py --target` takes. Loudness passes within 1 LU of the target (0.5 LU for broadcast); true peak must be at or under its ceiling.

| Target | Size | Frame rate | Length | Loudness | Safe area (keep words, faces and logos inside) |
|---|---|---|---|---|---|
| `vertical` (Reels, TikTok, Shorts) | 1080x1920, 9:16 | as shot: 24, 25, 30 (or 50, 60) | per platform, re-check | -14 LUFS, TP -2 dBTP | clear the top 14%, bottom 35% and 6% each side: on 1080x1920 that is 270 px top, 672 px bottom, 65 px each side, leaving a 950x978 area |
| `landscape` (YouTube, the web) | 1920x1080 or 3840x2160, 16:9 | as shot | any | -14 LUFS, TP -2 dBTP | 5% each edge for words |
| `square` (feeds) | 1080x1080, 1:1 | as shot | per platform | -14 LUFS, TP -2 dBTP | 5% each edge |
| `portrait` (feeds) | 1080x1350, 4:5 | as shot | per platform | -14 LUFS, TP -2 dBTP | 5% each edge, plus the bottom 15% when shown as a Reel |
| `broadcast` | the spec's size | the spec's rate | the spec's | -23 LUFS, TP -1 dBTP (EBU R128), or the spec's | the spec's |

The vertical safe area is the strictest one shared by the three big platforms, so one render works on all of them. If a version is for one platform only, its own template may give more room.

## 2. Export settings

For files that will be uploaded and re-encoded by a platform:

- **Container and codec:** MP4, H.264, High profile, progressive (no interlacing), 4:2:0, 8-bit.
- **Bitrate:** variable. At least 8 Mbps for 1080p at 24 to 30 fps, 12 Mbps at 50 to 60 fps, 35 to 45 Mbps for 2160p at 24 to 30 fps and 53 to 68 Mbps at 50 to 60 fps. Vertical 1080x1920 is treated as 1080p. More is fine; the platform re-encodes anyway, so give it a clean master.
- **Frame rate:** the rate it was shot and edited at. Never convert 24 to 30 at export.
- **Colour:** SDR Rec.709, with the colour tags written (`bt709` primaries, transfer and matrix) so players do not guess. Full-range footage is converted to limited (TV) range.
- **Audio:** AAC-LC, 48 kHz, stereo, 320 kbps or more (or 384 kbps, the YouTube figure). Mastered to the target in section 1, measured after this encode.
- **The `faststart` flag** (the index at the start of the file) so it plays while loading on the web.
- **A master too,** when the owner wants one to archive: ProRes 422 HQ or DNxHR HQ in a `.mov`, same size and rate, with the same mix.

An example that meets this for a 1080x1920 file at 30 fps, from a finished edit with its sound mixed (`<in>` is the edit's own export):
```bash
ffmpeg -i <in> -vf "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -b:v 12M -maxrate 16M -bufsize 24M \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 \
  -c:a aac -b:a 320k -ar 48000 -movflags +faststart bakery_saturday-bake_vertical_30s_v1.mp4
```
The `setparams` filter is what makes the colour tags stick; the output flags alone can leave them unset. It only labels the picture, it does not convert it. Use it only when the edit's export is already Rec.709 in limited range. Footage that is full range, log or another colour space is converted first, in the editor or with a conversion filter (for full range to limited, `scale=in_range=pc:out_range=tv` before `setparams`), then labelled. A very still picture can come out under the bitrate even so; that flag may be kept with a written reason once the picture has been looked at.
Loudness is set in the mix, not by an export filter, then measured on this file.

## 3. Hand-off

- **Names say what each file is:** `<project>_<film>_<target>_<length>_v<n>.mp4`, for example `bakery_saturday-bake_vertical_30s_v2.mp4`. No spaces, no "final_final".
- **One folder per delivery** in the project, next to the paper edit: every render, every caption file (`.srt`, and `.vtt` for the web), the cover frame as a PNG, the contact sheets, and a `DELIVERY.md` listing each file with its target, length, loudness, true peak, where it goes and the caption for posting.
- **The edit project is saved** with its media paths relative to the project where the editing tool allows it, so the owner or another editor can reopen it.
- **Licences** for every track, effect and stock clip are listed in `DELIVERY.md`, with their source and date.
- Hand the owner the folder as files they can click. You never upload, post or schedule.

## 4. Delivery checklist

1. Was each platform's own spec re-read today, with the date written in the paper edit?
2. Does every version named in the paper edit exist, named by the naming rule?
3. Does `tools/video-check.py --target <target>` pass on every file: size, rate, codec, pixel format, colour tags, audio, loudness, true peak?
4. Is each file's frame rate the one it was shot and edited at?
5. Is there a caption file beside every version with speech, passing `tools/caption-check.py`?
6. Is there a cover frame, a contact sheet per film, and a `DELIVERY.md` with every licence?
7. Was the edit project saved so it can be reopened?
8. Has nothing been uploaded, posted or scheduled?

## Sources

Read on 9 Dec 2026 and summarised here in our own words. Re-check before each delivery.
- YouTube Help, recommended upload encoding settings: https://support.google.com/youtube/answer/1722171
- Sprout Social, social media video specs guide: https://sproutsocial.com/insights/social-media-video-specs-guide/
- Meta's vertical safe-zone margins (14% top, 35% bottom, 6% sides), as repeated in several 2026 guides, for example https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide. TikTok publishes its safe zone only as a template, and third-party guides disagree on exact pixels; the margins above are the cautious choice, not an official TikTok number.
- EBU R 128, loudness for broadcast: https://tech.ebu.ch/publications/r128
