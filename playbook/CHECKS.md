# Checks

The checks the gates ask for, with a way to run each one using nothing but this plugin and what most machines already have. The tools are in the plugin folder's `tools/` folder, beside `playbook/`. Below, `<plugin>` means the plugin folder: the one that holds `playbook/`, `tools/` and `agents/`. They need Python 3 and nothing else.

## 1. Screenshots at three sizes

Every design is shot at 375x667 (small phone), 390x844 (phone) and 1440x900 (desktop).

Pick the first that works:
1. **A browser tool in the session** (a built-in browser pane, Playwright or Chrome tools). Resize to each size, load the page, take a full-page screenshot.
2. **`tools/shoot.sh`**, which uses an installed Chrome, Chromium or Edge in headless mode:
   ```bash
   bash <plugin>/tools/shoot.sh path/to/page.html studio/design/shots/home
   ```
   It writes `home-375.png`, `home-390.png` and `home-1440.png`, each laid out at exactly that width. It shoots the first screen only; scroll the page in a browser tool, or ask the owner, to see the rest.
3. **Neither available:** say so, mark the screenshot lines of the gate unverified, and ask the owner to send screenshots.

Then **look at every picture yourself.** The scans catch contrast and placeholders; overlaps, clipping and uneven spacing on the small phone are caught by eye.

## 2. Contrast, measured

```bash
python3 <plugin>/tools/contrast.py "#1A1A1A" "#F3EEE4"
```
It prints the ratio and whether it passes WCAG 2.1 AA for normal text (4.5:1) and large text (3:1: 24 px, or 19 px bold). Check every text colour against the background it sits on, including text on pictures (sample the lightest part of the picture behind it). Never judge contrast by eye.

## 3. Copy and slop scan

```bash
python3 <plugin>/tools/scan.py path/to/page.html path/to/caption.txt
```
It reads HTML, Markdown or text and flags, line by line:
- em dashes;
- placeholder text (lorem ipsum, TODO, TBD, "your text here", `[ADD`, `[PROOF NEEDED`);
- placeholder images (placeholder services, `placehold`, `via.placeholder`, `picsum`, `unsplash.it`);
- hype words and fake urgency ("revolutionary", "game-changer", "unlock", "supercharge", "seamless", "act now", "limited time" and the rest of its list);
- engagement bait ("comment below", "tag a friend", "link in bio" used as the whole idea);
- word budgets broken on buttons (over 3 words) and headings (over 8).

Every flag is fixed, or kept with a one-line written reason. An open placeholder (`[PROOF NEEDED: ...]`, `[ADD: ...]`) is the right thing to show when a fact is missing: it is flagged so it cannot be forgotten, and it is kept and listed in the report until the owner supplies the fact. The scan is a floor, not taste: a page with no flags can still be bad.

**Things the scan cannot see, so look for them by eye** (the usual signs of a template or AI-made design):
- a purple or blue-to-purple gradient, glow orbs, glassy blobs, lens flares;
- emoji used as icons, or one generic icon set with no relation to the product;
- three equal feature cards in a row under a centred hero;
- a "trusted by" row of logos the project has not earned;
- testimonials, star ratings or numbers with no source;
- everything centred, everything the same size, nothing leading;
- stock photos of people pointing at laptops;
- text that says nothing ("Empower your journey").

## 3b. CSS audit

```bash
python3 <plugin>/tools/css-audit.py path/to/styles.css path/to/page.html
```
It reads CSS files or the `<style>` blocks of HTML and flags, by line: font sizes not from a token, margins, padding and gaps off the 4 px grid or off the spacing scale (`--scale` sets the project's own), raw colours outside the token block (`:root`), transition and animation times and curves typed by hand, `transition: all`, transitions on layout properties, animations that run forever, `:hover` rules not inside `@media (hover: hover)`, and animation with no `prefers-reduced-motion` anywhere. It also lists every distinct corner and shadow value, so a second card or shadow is easy to spot. It answers the lines marked (audit) in `design/consistency.md` section 5 and lines 4 and 11, and part of line 10, of the motion audit in `design/interaction.md` section 5. It does not check named colours, rem or em spacing, rules inside `@keyframes`, or native CSS nesting; look for those by eye. Each flag is fixed or kept with a written reason.

## 4. The fresh critic

A subagent that has not seen the work scores it. Give it only: the screenshots (or the file), the brief, and the references named in the brief's aim. Ask it to score each line out of 5 and give one sentence of reason per line:

1. The one idea is clear in five seconds.
2. The reading order is the one the brief wrote down.
3. Type: sizes step clearly, nothing too small, lines a good length.
4. Spacing: consistent, aligned, room to breathe.
5. Colour: one accent, used for what matters; contrast holds.
6. Pictures: real, well cropped, on subject.
7. Words: plain, specific, within budget, sound like the project's voice.
8. It fits the project's brand files.
9. It holds up beside the references.
10. It does not look like a template or AI.
11. Phone, tablet and desktop all work.
12. A stranger knows what to do next.

A line under 4 is fixed, or declined with a written reason (a critic's ask can be refused if it would make something untrue or break the brand). Keep the same critic across rounds where you can, so it sees the change.

## 5. Video

Video needs `ffmpeg` and `ffprobe`. Without them, say so and mark the measured video lines of the gate unverified. Measure the final encoded file, never the timeline.

```bash
python3 <plugin>/tools/video-check.py --probe footage/*.mp4
python3 <plugin>/tools/video-check.py --target vertical --holds 0-1.5,12-14 --sheet studio/design/shots/film-sheet.png film_vertical_v1.mp4
```
`--probe` describes each source file for the footage log. `--target` (`vertical`, `landscape`, `square`, `portrait`, `broadcast`, `none`) checks the spec in `video/delivery.md` section 1: size, frame rate, codec, pixel format, colour tags, bitrate and audio, then measures freezes over 0.5 s, black frames, every picture change with its time (a cut, or a stop-motion step), possible flash frames (two hard cuts under 3 frames apart), integrated loudness and true peak, all in one pass. `--holds` takes the planned holds from the paper edit, so a planned freeze is reported, not flagged. `--lufs` and `--tp` take an owner's written spec. `--sheet` writes a contact sheet of up to 64 frames; look at all of it.

```bash
python3 <plugin>/tools/caption-check.py --fps 30 film_vertical_v1.srt
```
It flags captions with more than 2 lines, a line over 42 characters, a reading speed over 17 characters a second (the default; see `video/captions.md` section 2), under 0.83 s or over 7 s on screen, overlaps, gaps under 2 frames, and em dashes. It cannot hear: read along with the audio once to check the words match.

The seam and seek checks for drawn or looping motion are in `MOTION.md` section 5. Each flag is fixed or kept with a written reason. Then watch it all, with sound and muted. For a product film, also run `tools/film/gate.py` as `film/GUIDE.md` step 8 shows. It needs NumPy.

## 6. Build checks

The project's own full local check (types, lint, tests, build), as its `README.md`, `CLAUDE.md` or `package.json` names it. If none is named, ask once; do not invent one. When you run only some test files, build the list first and stop if it is empty: some test runners treat an empty list as "run everything". Then the real journey: signed out in a private window, on the real device or the published preview.
