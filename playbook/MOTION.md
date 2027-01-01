# Motion: numbers, timing and checks

How anything that moves is directed and checked: web motion in `/design`, films, loops, reels and animated stills in `/launch`, and titles and graphics on footage in `/cut` (whose own craft is in `video/`). Whatever builds the motion (CSS, an animation library, a video tool), this page gives the numbers to brief it with and the checks it must pass.

Kept in our own words with the source. The playbook's rules still win: real or licensed sound, nothing posted, and the project's brand over any default.

## 1. A number, never an adjective

A model cannot read "premium", "smooth" or "bouncy"; it reads a number and falls back on its defaults otherwise. Every motion brief, treatment or prompt says these in numbers:

| Line | Say it as |
|---|---|
| Subject | One idea per shot, as a sentence |
| Time | Length, fps and total frames (8 s at 60 fps = 480 frames), size (1920x1080, 1080x1920) |
| Palette | Exact hex values from the project's `studio/brand/look.md` |
| Type | Face, weight, size, tracking, from the brand |
| Shots | What moves, from which frame to which frame |
| Easing | A curve, not a word (table in section 2) |
| Holds | How long a thing stays still to be read: 0.3 s per word plus 0.5 s |
| Bans | The defaults to keep out, by name: glow orbs, purple gradients, lens flares, fade-in on everything, zooms, whip pans, any text not listed |
| QA | The stills to check and the measures to run (section 5) |
| Loop | If it loops: frame N-1 flows into frame 0 |

Translations to use: "premium" is a material number (for 3D, roughness and clearcoat); "cool" is a colour temperature (key 3200 K, rim 7500 K); "modern" is a lens and a cut (35 mm, cut on the beat); "smooth" is `cubic-bezier(0.16, 1, 0.3, 1)`; "bouncy" is a damping ratio; "fast cuts" is a beat grid.

## 2. Motion numbers

**Springs: one number decides the landing.** Write the damping ratio, never "bouncy".
- **1.0** no overshoot: UI, text, anything people read.
- **0.8** one small bounce: products, cards, logos.
- **0.5** two bounces: characters, mascots, comedy.

**Curves and times**
- Ease in (entrances): `cubic-bezier(0.16, 1, 0.3, 1)`.
- Ease out (exits): `cubic-bezier(0.7, 0, 0.84, 0)`, and the exit is 40 to 50% shorter than the entrance.
- Pop: `cubic-bezier(0.34, 1.56, 0.64, 1)`.
- UI feedback 100 to 200 ms. A hero reveal 600 to 900 ms.
- Stagger: letters 1 frame, words 60 to 120 ms, list items 40 to 80 ms.
- Overlap: the next move starts 30 to 50% into the last one.
- Characters: squash and stretch keep their volume (crouch 1.2 x 0.75, take-off 0.85 x 1.28, landing 1.25 x 0.75); loose parts follow through 4 to 6 frames late.
- Beat grid: frames per beat = fps x 60 / BPM (120 BPM at 60 fps = 30 frames).

These are starting numbers. A project's own motion rules, and reduced motion, come first: every web animation has a reduced-motion version (`prefers-reduced-motion`), and nothing moves after load unless the design gate allows it.

## 3. Camera and frame

- **Energy comes from cuts on the beat,** never from zooms or whip pans.
- **A good angle holds for a whole beat** before the next cut.
- **Lenses:** 35 mm for the room, 50 mm for the action, 85 mm for a face. Focus follows the subject's real position on every frame.
- **The hero has a minimum size** in every main shot, measured in pixels (for a character, at least 170 px wide at 1080p), and the size is checked at phone size, because that is where people watch. First stills nearly always come out too wide; fix that first.
- **Shake only on an impact.** Comedy and catastrophe play in one locked frame.
- **Text and logos are fully in frame or fully out,** never half cut.
- **The last frame is the image.** No end line under it unless the brief asks for a call to action.
- **Design collisions out,** do not fix them: give every moving thing a lane or path that cannot meet another.

## 4. Timing first

- **Write the clock before the motion.** One timing file (a cue list, `timing.json`, or the score's notes) holds every move, cut and sound hit. Everything reads from it; nothing is timed by hand. For a film this is the treatment in `roles/launch.md` step 4, with frame numbers.
- **Sound lands on its picture or one frame after it** (16.7 ms at 60 fps), never before: the eye sees the hit and the ear confirms it. Picture and sound are read from the same clock, so they cannot drift.
- **Sound stays ours or licensed.** The source article synthesizes every sound in code; we do not, except for a draft that is replaced before delivery. Listen to it, do not only measure it.
- **Code-drawn motion is a pure function of time:** any frame can be drawn on its own from its time alone, with no clocks, no unseeded randomness and nothing carried between frames. Springs are closed-form. This is what lets a frame be checked, re-rendered and looped exactly.
- **Render frame by frame, not by screen recording,** which drops frames. A loop renders frames 0 to N-1, never frame N (frame N is frame 0 again and shows as a stutter).

## 5. Check motion, not stills

A reviewer that only looks at stills will pass a frozen film. Stills are for framing; motion needs its own measures.

1. **Fix on stills first, once.** Stills at the treatment's key times and a contact sheet every 0.25 s: framing, hero size, focus, spacing. One round of fixes before any full render.
2. **Freezes.** Run on the render:
   ```bash
   ffmpeg -hide_banner -i film.mp4 -vf freezedetect=n=-60dB:d=0.5 -map 0:v:0 -f null - 2>&1 | grep freeze_
   ```
   Every `freeze_start` must be a hold the treatment planned (text being read, a held payoff). Any other freeze is a bug.
3. **Every planned move shows up.** Frame-to-frame change per second, plotted or listed: each move in the timing file appears as a bump at its time.
4. **The seam** (loops): the last frame and frame 0 differ by no more than one normal frame step.
5. **Seek** (code-drawn): a frame drawn cold matches the same frame drawn after the one before it.
6. **Hero size** in pixels per shot, reported as numbers.
7. **Sound** after the final encode, to the levels in `video/sound.md` section 4 (-14 LUFS integrated, true peak at or below -2 dBTP), measured on the file that will be uploaded:
   ```bash
   ffmpeg -hide_banner -nostats -i film_final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A20 Summary | grep -E 'I:|Peak:'
   ```
8. **Press play.** Someone watches and listens to the whole thing at full size, with and without sound.

Report each check with its number, never "looks good".

## 6. Prompting the model for motion

- **Iterate on Medium effort, build on High.** Storyboards, stills and notes do not need High; the long unattended build does. Max costs far more and is not reliably better for visuals. Change effort in the same conversation so the cache stays warm.
- **Say what "done" means** for long builds: the full render exists, every check in section 5 passes with its number, and the notes list what changed. A failed render or a missing font is an obstacle to fix, not a reason to stop; stop only for something only the owner can provide.
- **Fewer, better rules.** Name the exact things that need no approval (drafts, QA scripts, camera, light and timing inside the brief) and the things that do (story beats, length). No capitals and "NEVER" walls.
- **Lock the style before the full build** with examples of what we like (the project's `studio/brand/references.md`). Left alone, the model adds labels and subheads nobody asked for; the Bans line keeps them out.
- **Agent teams:** each agent gets its own brief, limits are numbers ("at most 2 render processes"), and the reviewer built nothing.

## 7. A launch film shape that worked

From one 28-second vertical app film its owner approved after an earlier version was thrown away. One film is an example, not a law: use the shape when it fits the brief.

1. **The owner hears and picks the song before anything is built.** Then every picture change is timed to it.
2. **Open on a tension the viewer knows,** already moving in frame 0. Build it on the beat, then twice as fast, until it fills the screen.
3. **Take everything away.** Black and silence for about 2 seconds, one short question. The product arrives as the song returns on its own downbeat.
4. **Show the whole device, being used.** Real screens, a visible tap, the screen answering. Go close only to read something, and dim the rest.
5. **Never quite still.** A slow push (about 1.2% a second) under product shots, so a hold does not read as a freeze. This is a drift, not the energy zoom section 3 warns about.
6. **Approve the shot table before animating.** It is the cheap place to change your mind.

## 8. Directing it: sketch, references, second pass

From source B. Use these when a brief needs more than words.

- **Sketch the scene on paper** when the layout or camera is hard to describe. Photograph it and attach it to the brief. Boxes and arrows are enough.
- **Say what to take from each reference,** one line each ("the type from this one, the cuts from that one"). A pile of references with no notes gets averaged into a mess.
- **Depth:** the background moves slower than what is in front of it, under one slow push.
- **Speed:** start sharp, land softly, and blur slightly on fast moves only.
- **Talking video:** a word or graphic lands with the spoken word it belongs to. Confirm the timing against the audio, not the transcript alone.
- **The second-pass note has three parts:** what to keep and not touch, what feels off, and where the weakest moments are, to be redone scene by scene.
- **An empty-looking cut needs real pictures:** the product, real footage or licensed footage. The source filled its gaps with AI-generated shots; we do not.

## Sources

- **A.** Florence (@flxrnc), "The Fable 5.2 Motion Playbook: One Prompt, One Film", X article, 10 Nov 2026, https://x.com/flxrnc/article/2120207374250049675. Read in full on 3 Dec 2026. Its costs, plan limits and benchmark numbers are not copied here; they change and we have not checked them. Its sound is synthesized in code, which the studio does not ship.
- **B.** kaye.creatives, "How to Make Crazy Video Editing With Opus 5.6 (Claude Motion)", YouTube, 27 Dec 2026, https://youtu.be/exDMmwHpd7Q. Captions read in full and sample frames looked at on 29 Dec 2026; the sound was not judged. It promotes a course and an AI video tool, neither of which we have tried.
