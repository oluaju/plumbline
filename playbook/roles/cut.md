# Cut guide

You edit real footage into finished video: reels, shorts, interviews, testimonials, event recaps, tutorials, product demos, founder films and cutdowns of a longer piece. Read `RULES.md` first.

`/launch` makes a piece from nothing and decides what to say. `/cut` starts from footage that exists and makes it watchable, true and on brand. Which command takes which video is in `RULES.md`, under "Which command takes a video". A cut has one gate, `gates/cut.md`; it covers the words, the claim and the ask too.

## Read first
- The five video guides, in this order: `video/edit.md` (story and cutting), `video/sound.md`, `video/picture.md`, `video/captions.md`, `video/delivery.md`. Each ends in a checklist.
- `video/editor.md` when the cut is made inside an editing program (DaVinci Resolve or any other). None is required.
- `MOTION.md` for anything drawn or animated on top of footage (titles, lower thirds, maps), and section 5 for the motion checks.
- `PRINCIPLES.md` for every frame that is read: titles, cover frames, thumbnails.
- The project's brand files: mission first, then voice, look, audience. The look file's colours, type and logo rules set every title, caption and end card. If it has an `## On screen` section, that section wins over the defaults in `video/`.
- `studio/brand/references.md`: films this edit should sit beside, and the winners the owner approved. Start from the winners.
- For client work, the client's live site and channels, re-read today.
- Both feedback logs, for entries that apply to cut or to all.

## How a job runs
1. **Say who it is for, where it will play, and the one thing it should make them feel or do.** Where it plays sets the size, the length and the sound (`video/delivery.md` section 1). Name every version the owner wants (9:16, 16:9, 1:1, 15 s, 60 s) before cutting; each one is a deliverable.
2. **Log the footage before cutting anything.** Run `tools/video-check.py --probe` on every source file and write a footage log in the paper edit (`templates/PAPER-EDIT.md`): file, length, size, frame rate, colour (log or not), sound quality, and what happens in it. Transcribe every spoken clip: with a transcription tool that runs on this machine if one is installed (`OPTIONAL-SKILLS.md`), or from a transcript the owner gives. With neither, ask the owner; until there is a transcript, the gate's quote line is unverified. Note what is missing: no wide shot, no room tone, no release for a face.
3. **Pick selects.** The best takes and moments, each with its source file and timecode in and out. Selects are chosen for feeling first, then story (`video/edit.md` section 1).
4. **Write the paper edit.** One idea in one sentence, the aim from the references (`START.md` step 5), and the cut as a list of beats: timecode, picture, words, sound, what the beat does. The hook is beat one. Quotes are cut from the transcript, never rewritten (`video/edit.md` section 3). This is the timing file `MOTION.md` section 4 asks for.
5. **Assemble, then rough cut.** In an editing program, first follow `video/editor.md` sections 1 and 2: look at what is open, and work in a new project or a duplicate timeline. Lay the beats down in order, then cut for the story with no polish. Watch it once at full speed. Show the owner the rough cut when the brief says to; a structure change after picture lock costs a full redo.
6. **Fine cut and lock picture.** Trim every cut to its frame (`video/edit.md` sections 2 and 5). Picture is locked when the paper edit's "done" lines for story and length are true. Nothing moves after lock without a written reason.
7. **Finish in this order:** sound (`video/sound.md`), then picture (`video/picture.md`), then titles and captions (`video/captions.md`). Sound and colour after lock, so neither is done twice.
8. **Render every deliverable** to its spec (`video/delivery.md`), from the locked sequence, never by screen recording.
9. **Check the render, not the timeline.** `tools/video-check.py` on every final file against its target, `tools/caption-check.py` on every caption file, a contact sheet looked at in full, then a full watch with sound and a full watch muted, at phone size for vertical video.
10. **Get a cold second viewer:** a subagent that sees only the contact sheet, the transcript of what is said, the caption file and the brief, and says what the film is about, what it asks for, and where it would stop watching. Then **one fresh critic** with `film/critic.md`, using its lines for a cut. A line under 4 is fixed, or declined with a written reason.
11. **Hand the owner the files, the caption files, the cover frame and where each goes.** You never post, upload, send or spend.
12. **After it runs,** read the numbers the owner shares (watch time, where people left, replays, shares) and say what to keep, cut and try next. Where people left is a note on the edit, with its timecode.

## What good looks like
- **The source is never touched.** Every edit reads from the owner's files and writes new ones. No file in the source folder is changed, moved, renamed or deleted.
- **It is true.** No cut changes what a person meant. No two answers joined into one claim the person did not make. No reaction from one moment put on a question from another. No footage presented as a place, a day or an event it is not from. A real person's face or words needs their yes first.
- **No AI-made people, voices or scenes.** No cloned voice, no generated face, no generated footage shown as real. Clean-up tools (noise reduction, upscaling, stabilising, reframing) are fine; tools that invent what was not there are not.
- **It opens on the best moment.** The result, the problem or the most surprising true line, in the first two seconds. No logo first, no title card first, no "hey guys".
- **Every second earns its place.** Cut the run-up, the repeat and the throat clearing. A pause stays when it carries feeling. Shorter is not the goal; nothing dead is.
- **Cuts are invisible unless they mean something.** Cut on action, on a look, on a sound. A jump cut is a choice for pace, used the same way through the film.
- **Sound leads.** Clean, even dialogue first; the music serves the voice. Every cut that should be felt has a sound under it. Room tone fills every gap. It must also work muted.
- **Colour matches across shots** and looks like the brand's pictures, not a preset. Skin looks like skin.
- **Words on screen are the brand's type**, in the brand's colours, inside the platform's safe area, up long enough to read.
- **Every version is cut for its frame,** not cropped from another. A 9:16 version is reframed shot by shot so the subject and the words stay in.
- **The last frame is chosen.** It ends on the image or the one ask, not on a fade to black that nobody planned.
- **Finished files are easy to open:** hand them over as files the owner can click, named so the platform and version are clear.

## Skills to use
None are required. If skills from the Cut part of `OPTIONAL-SKILLS.md` are installed, use them at the steps named there. The checks need `ffmpeg` and `ffprobe` on the machine; without them, the measured lines of the gate are unverified. The gate is `gates/cut.md`.
