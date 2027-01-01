# Product film guide

How `/launch film` makes a short film of a real product: a launch film, a release film, an app promo or a teaser. It is the method and the tools behind one 28-second vertical app film that its owner approved, after an earlier version was thrown away. One film is an example, not a law.

A product film is one idea, said with very few words, with the real product close up and every change landing on the music. Read `MOTION.md` sections 4, 5, 7 and 8, then `film/craft.md` and `film/sound.md`, before the treatment.

Not for: camera footage of people, places, events or the product. That is a cut: say so and run it by `roles/cut.md` (`RULES.md`, "Which command takes a video").

## What it is made with

Everything needed is free. Only the song may cost money, and the owner chooses and licenses it.

| Job | Tool | Where |
|---|---|---|
| Directing, writing and code | Claude Code | https://github.com/anthropics/claude-code |
| Screens of the real app, and one picture per frame | Playwright (Apache-2.0) with Chrome or Chromium | https://github.com/microsoft/playwright |
| Joining frames, sound edit, loudness, measuring | FFmpeg | https://github.com/FFmpeg/FFmpeg |
| Reading the sound in the gate | NumPy | https://github.com/numpy/numpy |
| Reading the words off the frames in the gate (optional) | Tesseract (Apache-2.0) | https://github.com/tesseract-ocr/tesseract |
| Type in the original film | Bricolage Grotesque and Geist (both OFL-1.1) | https://github.com/ateliertriay/bricolage and https://github.com/vercel/geist-font |
| Song in the original film | one licensed track from a music library | not included, and not ours to share |

Use the project's own fonts, not the original film's. No AI video, no template, no editing program.

## Set up

Node 18 or later, Python 3, `ffmpeg`, and Chrome. In the film's folder:

```bash
npm init -y && npm install playwright
python3 -m pip install numpy
```

If Chrome is not installed, run `npx playwright install chromium`. If something cannot be installed, say so and mark the checks that need it unverified.

## The run

1. **Brief.** Who it is for, the one action, the facts it may use, and the tension: something true and slightly uncomfortable in the viewer's life that the product answers.
2. **Song first.** The owner supplies a licensed song and hears the stretch you mean to use. Measure its tempo, its first downbeat and where the energy lifts. Choose one unbroken stretch where the lift can land on the reveal. No song yet: time to a plain beat, call it a draft, and ask.
3. **Treatment.** Copy `templates/film/TREATMENT.md` and `templates/film/SOUND.md` into the film's folder and fill them in. Every change is on a beat. **Show the owner the shot table and wait for a yes.** Changing a table is cheaper than changing a film.
4. **Screens.** Capture the real product:
   ```bash
   node <plugin>/tools/film/capture.mjs FILM_FOLDER http://localhost:3000/page home "#buy"
   ```
   This saves `captures/home.png` at phone size, and the position of each selector in `captures/home.json`, so the finger lands on the button. For a signed-in screen, write a small Playwright script for that app: made-up sample names, and every server call answered inside the script so nothing reads or writes live data. Never redraw the interface.
5. **Build one page,** `film.html`, following "The page" below.
6. **Stills first.** Look at one from every shot, and fix what is cut off, doubled or hard to read:
   ```bash
   node <plugin>/tools/film/render.mjs FILM_FOLDER --stills shots 0 3.5 4.5 8
   ```
7. **Render, then add the sound:**
   ```bash
   node <plugin>/tools/film/render.mjs FILM_FOLDER silent.mp4
   python3 <plugin>/tools/film/master.py silent.mp4 song.mp3 film.mp4 --map SOUND.md
   ```
8. **Gate,** with sound and muted. Fix and run again until both pass. Never loosen a number to get a pass; if a number is wrong for this film, tell the owner and list it as declined.
   ```bash
   python3 <plugin>/tools/film/gate.py film.mp4 --format 9:16 --length 28 --map SOUND.md --treatment TREATMENT.md --report gate.md
   python3 <plugin>/tools/film/gate.py film.mp4 --format 9:16 --length 28 --map SOUND.md --treatment TREATMENT.md --muted --report gate-muted.md
   ```
   Then run the freeze check in `MOTION.md` section 5.
9. **Critic.** One fresh subagent with `film/critic.md`. A line under 4 is fixed, or declined with a written reason. It cannot hear: the owner's own listen is the real sound test.
10. **Hand over** the file, both gate reports, the critique, and what is made up or drawn. Never post it.

## The page

- `film.html` is the size of the film (1080 x 1920 for vertical) and sets `window.__film = { width, height, fps, frames }`.
- `window.__ready` is a promise that settles when fonts and pictures have loaded.
- `window.__seekFrame(n)` draws frame `n` from its number alone. No CSS animations, timers or randomness, so any frame can be drawn on its own.
- Keep shots, camera moves, screens, taps and captions as short tables at the top of the script. Timing changes then touch one line.
- Keep words and buttons out of the top 110 and bottom 320 pixels of a vertical film, where the apps put their own controls.

## See one

`examples/film/` is a 14-second film for the made-up Corner Bakery, built with these tools. Its sound is a plain draft beat made in code, there only so the timing can be checked. A real film replaces it with a licensed song.

## When the owner gives notes

Two notes changed the original film most: that the music was wrong, and that the whole phone and the product in use had to be seen. Ask what feels wrong and what they want to see. They do not need to know how to fix it.
