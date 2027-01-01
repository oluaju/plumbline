# Captions and words on screen

Most short video is watched muted, and some viewers cannot hear it at all. Captions are part of the edit, not an extra. Read it at `roles/cut.md` step 7, after sound is final, and run its checklist (section 5).

## 1. Two kinds, and when

- **Sidecar captions** (an `.srt` or `.vtt` file uploaded beside the video) for every version with speech, wherever the platform takes them. Viewers can turn them off, they are searchable, and screen readers and translators can use them.
- **Burned-in captions** (drawn into the picture) for vertical social video, where many viewers never turn captions on. They are designed: brand type, safe area, one style.
- Many films need both. A burned-in version still gets a sidecar file where the platform allows it, so captions do not double up: upload the sidecar to the platforms that show captions on top, and the burned-in render to those that do not.

## 2. Writing them

- **Word for word** from the final audio. Clean verbatim: drop "um" and false starts, never change meaning, grammar or a person's words.
- **Made last,** from the locked and mixed film. A caption file from an earlier cut drifts.
- **At most 2 lines and 42 characters a line.** One line when it fits.
- **Reading speed at most 17 characters a second** by default. That is stricter than Netflix's English guide (up to 20 for adult programmes, 17 for children's), because short video is read on a phone while the picture moves. Use `--cps 20` only when the owner's spec says so. If a line is faster, it stays on longer, or the edit gives it more time. Never paraphrase a quote to fit.
- **Each caption stays at least 0.83 s** (five sixths of a second) and no more than about 7 s. Captions either touch or leave a gap of at least 2 frames, so a change is seen.
- **Break lines at natural phrases:** not between an article and its noun, a first and last name, or a verb and its "not".
- **Speakers are named** where it is not clear from the picture who is talking (`ANA:` or a dash for a new speaker), and **meaningful sounds are described** in brackets: `[door slams]`, `[music stops]`, `[laughs]`. Music is named by its title when that matters.
- **Numbers, names and terms** are spelt the way the project's voice file spells them.
- **Timing:** the caption appears with the first sound of its words, give or take 2 frames, and leaves when they end.

## 3. Burned-in style

- **Brand type and colour** from `studio/brand/look.md` (`## On screen` if it has one). The weight is bold enough to read on a phone; the size is at least about 4.5% of the frame height (around 86 px on a 1080x1920 frame) for vertical video.
- **Contrast measured** against the lightest part of the frame behind it (`tools/contrast.py`); add a plain band or a soft shade in a brand colour when the footage fights it.
- **Inside the safe area** for every platform the version goes to (`video/delivery.md` section 1). Never under the caption bar, the buttons or a face's mouth.
- **One style per film.** Word-by-word highlight is allowed when the brief asks for it: one accent colour on the word being said, from the brand, with no bounce and no emoji. Captions never cover the punchline or the product.
- **No more than 2 lines on screen,** even in a word-by-word style; 3 to 5 words at a time reads best on a phone.

## 4. Other words on screen

- **Titles, labels and lower thirds** follow `video/picture.md` section 3 and stay up for 0.3 s per word plus 0.5 s.
- **Every on-screen word** goes through `tools/scan.py` with the captions: no hype, no fake urgency, no em dash.
- **Quoted text is exact,** with its source named (`roles/launch.md`).
- **Audio description:** where the film's meaning is in the picture alone (on-screen text with no voice, a silent demo), say what is shown in the voiceover, or write a short text version for the owner to post with it. On a website that hosts the film, WCAG 2.2 asks for audio description at level AA (1.2.5); a text version alone meets level A (1.2.3).

## 5. Captions checklist

1. Does every version with speech have a sidecar caption file made from the final mix?
2. Does `tools/caption-check.py` pass: at most 2 lines, 42 characters a line, 17 characters a second, at least 0.83 s each, no overlaps?
3. Is every caption word for word with the audio, with no meaning changed?
4. Are speakers named where it is unclear, and meaningful sounds described?
5. Do line breaks fall at natural phrases?
6. Are burned-in captions in brand type and colour, with measured contrast, inside every platform's safe area?
7. Do captions never cover the punchline, the product or a face's mouth?
8. Does every on-screen word pass `tools/scan.py`?
9. Where meaning is only in the picture, is it said in the voiceover or a text version?

## Sources

Read on 9 Dec 2026 and summarised here in our own words.
- Netflix Timed Text Style Guide, general requirements (two lines at most, 5/6 of a second to 7 seconds on screen): https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617
- Netflix English (USA) Timed Text Style Guide (42 characters a line; up to 20 characters a second for adult programmes, 17 for children's), re-read 1 Jan 2027: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977
- W3C, Understanding WCAG 2.2, 1.2.2 Captions (Prerecorded) and 1.2.5 Audio Description: https://www.w3.org/WAI/WCAG22/Understanding/
- DCMP Captioning Key, caption quality for speakers and sounds: https://dcmp.org/learn/captioningkey
- The burned-in size and words-per-screen numbers are starting points from short-form practice, not a standard.
