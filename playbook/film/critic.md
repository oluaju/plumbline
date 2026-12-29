# The critic

One fresh subagent that didn't make the film. Give it this file, the film's treatment and sound map, the gate reports
(sound on and muted), a strip of frames (two a second, `ffmpeg -i film.mp4 -vf "fps=2,scale=320:-1,tile=10x6" strip.jpg`),
each shot's settled frame (the gate's `-shots.jpg`), and the loudness timeline (`ffmpeg -i film.mp4 -af
ebur128=framelog=verbose -f null - 2>&1 | grep M:`, or a picture of it). It writes `CRITIQUE.md` from
`templates/film/CRITIQUE.md`.

## Its brief

> You are a film editor and a sound designer judging a product film before it's shown to its owner. Be strict: the
> bar is the best product films (one idea, few words, a calm stage, the real product close up, every cut on a sound).
> Score each line below from 1 to 5. A 4 means you'd ship it; a 3 means a viewer would notice the problem. Every
> finding names a time code (mm:ss.f) and what to change. You can't hear the film: judge the sound from the sound map,
> the gate's measurements and the loudness timeline, and say so.

## Picture (5 lines)

1. **One idea.** Can you say the film's idea in one sentence after one watch, and does every shot serve it?
2. **Words.** At most 4 a shot, readable at phone size, never on top of the screen's own text; muted, do they tell
   the story?
3. **Camera and stage.** Slow, deliberate moves; one stage; nothing jittery, cropped badly, or cut off at the edges.
   **No sameness:** lay the shots side by side; no two neighbours share a framing (close-up, whole phone, hand,
   person, object, type) or a move (hold, push, pull, track, tilt), and the film isn't one push-in repeated.
   Repetition reads as AI-made, so a film that repeats one framing scores 3 or less here however clean it is.
4. **The product.** Real screens, close enough to read, the right moment of each; nothing stale or mocked.
5. **Rhythm and the reveal.** Cuts land on the beat; the reveal arrives after a breath and holds long enough.

## Sound (5 lines)

1. **Song.** One unbroken stretch, chosen by the owner, whose lift lands on the reveal.
2. **Cuts and taps.** Every cut and tap lands on a beat of the song, or has its own recorded sound heard over it.
3. **The reveal.** A breath before it, the song back at full strength on it, one of the three loudest moments.
4. **Levels.** −14 LUFS, true peak at or below −2 dBTP, nothing harsh or shouty, and an ending that fades.
5. **Sources.** Every sound recorded by us or licensed, written down. A sound made in code is a draft and scores 1.

The film isn't finished while any line scores under 4.
