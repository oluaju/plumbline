# Picture: colour, framing and graphics

How the image is made consistent, true to the footage and on brand. Read it at `roles/cut.md` step 7, after sound, and run its checklist (section 5) before rendering.

## 1. Correct, then grade

Two jobs, in this order, on separate layers or nodes:

1. **Convert.** Log or raw footage is turned into Rec.709 first, with the camera maker's own conversion (a technical LUT or a colour space transform). Every later tool then works on a normal image. A "creative" LUT is never the first step.
2. **Correct, on the scopes, not by eye.** Waveform for brightness, RGB parade for colour casts, vectorscope for colour and skin.
   - Blacks sit just above 0 and highlights just under 100 on the waveform, unless the shot is meant to be dark or bright.
   - Something that should be neutral (a white wall, a grey shirt) has the three parade channels level.
   - Skin sits on or near the vectorscope's skin line, for every skin tone. Off the line is a cast.
3. **Match.** Shots that sit together match each other in brightness, colour and skin. Pick one hero shot per scene and match the rest to it.
4. **Grade, last and light.** The look comes from the brand's pictures (`studio/brand/look.md`, `## Pictures` and `## On screen`), not from a trending preset. A creative LUT, if used, is turned down until it supports the footage rather than replacing it.

**The monitor:** grade on a screen set to a standard mode (sRGB or Rec.709, no "vivid"), and check the result once on a phone at mid brightness, where most people will see it.

**HDR** only when the owner asks and the footage was shot for it; deliver SDR Rec.709 otherwise. An HDR file played on SDR phones without a proper conversion looks washed out.

## 2. Framing for every version

- **Reframe shot by shot** for each aspect ratio. A centre crop from 16:9 to 9:16 cuts off faces, hands and logos. Move the frame to follow the subject, and keep the move smooth (no jitter from automatic tracking left unchecked).
- **The subject fills the frame on a phone.** In 9:16, a face is at least a third of the frame width in a talking shot.
- **Safe areas** for each platform are in `video/delivery.md` section 1. Faces, words and logos stay inside them in every frame.
- **Stabilise** only shots that need it, and check the edges for warping. A little real handheld is fine; it is footage, not a fault.
- **Upscaling, denoising and sharpening** are clean-up and allowed; a tool that adds detail that was not there (a generated face, or a generated background passed off as the real place) is not. A generated background that makes no claim follows `RULES.md`, "Generated pictures and words on screen".
- **Speed changes** stay true: slow motion only from footage shot at a high frame rate (60 fps or more for half speed at 30). No frame-blended fake slow motion on faces.

## 3. Graphics on footage

- **Type and colour come from `studio/brand/look.md`.** Its fonts, its colours, its single accent. If the look file has an `## On screen` section (title size, lower third, caption style, end card, logo sting), follow it; if it has none, propose one to the owner and do not invent it into the file.
- **Type is set from real, licensed font files,** never letters drawn by an image or video model. A generated background or texture is used only as `RULES.md` "Generated pictures and words on screen" allows.
- **One graphic system per film:** one lower-third design, one title style, one position. A second style is a template smell.
- **Lower thirds** name a person or place the first time they appear: name, then role, in two lines at most, up for at least the reading time (0.3 s per word plus 0.5 s).
- **Contrast is measured** with `tools/contrast.py` against the lightest part of the frame behind the text. When the frame fights the text, add a plain band or a soft shade in a brand colour; do not add a glow.
- **Motion on graphics** uses the numbers in `MOTION.md` section 2. Text appears at its final place and value; no sliding, no count-up numbers.
- **Logos are whole and on screen fully or not at all,** never stretched, never on a busy frame (`MOTION.md` section 3).
- **Bans by default:** light leaks, lens flares, glitch transitions, film burns, zoom transitions, emoji stickers, animated subscribe buttons, purple glows. Each needs the brief to ask for it.

## 4. Cover frame and thumbnail

- **A real frame from the film,** or a still from the same shoot. Never a face or scene that is not in it.
- **One idea, readable at the size it shows** (a thumbnail is about 168 px wide in a feed list): one face or object, at most five words, brand type.
- Checked against `PRINCIPLES.md` and shot at its real size before handing over.

## 5. Picture checklist

1. Was log footage converted to Rec.709 before any look was applied?
2. On the scopes, are blacks and highlights in range, neutrals neutral, and skin on the skin line?
3. Do shots in the same scene match in brightness, colour and skin?
4. Does the look come from the brand's pictures, with any creative LUT turned down?
5. Was each version reframed shot by shot, with faces, words and logos inside the safe area in every frame?
6. Is every speed change from footage shot for it, and every clean-up tool one that invents nothing?
7. Do all titles and lower thirds use the brand's type and colours, in one system, with measured contrast?
8. Is every default ban (flares, glitches, zoom transitions, stickers) absent, or asked for in the brief?
9. Is the cover frame a real frame, readable at feed size?
10. Has it been checked on a phone at mid brightness?

## Sources

Read on 9 Dec 2026 and summarised here in our own words.
- ITU-R BT.709, the HD colour standard: https://www.itu.int/rec/R-REC-BT.709
- Sony, log and Rec.709 colour grading guides: https://helpguide.sony.net/di-app/cb/v1/en/Content/Color_correction_LOG.htm
- Alexis Van Hurkman, *Color Correction Handbook* (2nd ed., Peachpit, 2014), correction before grading and the skin tone line.
- StudioBinder, video colour correction and grading guide: https://studiobinder.com/blog/video-color-correction-color-grading-guide
- The thumbnail width, face size and slow-motion rule are common practice, stated here as starting numbers.
