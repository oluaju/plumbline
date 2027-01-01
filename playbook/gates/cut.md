# Cut gate

> A cut job is not done until every line is true. A line you could not check is reported as unverified. A line that cannot apply to this job (no dialogue, no music, one version only) is reported as not applicable, with one reason. Every measured line is measured on the final rendered file, never on the timeline.

- [ ] The source footage is unchanged: no file in the source folder was edited, moved, renamed or deleted.
- [ ] A footage log and a paper edit exist in `studio/briefs/`, from `templates/PAPER-EDIT.md`, with the one idea, the aim, the beats and every deliverable named.
- [ ] Every quote on screen or in a caption matches the transcript word for word. No cut changes what a speaker meant, joins two answers into a claim they did not make, or puts footage in a place, day or event it is not from.
- [ ] No AI-made people, voices or scenes. Clean-up tools are named in the report; nothing generated is shown as real.
- [ ] Generated pictures: none, or only what `RULES.md` "Generated pictures and words on screen" allows, with the owner's yes for this job written in the brief (and for paid calls, the number and cost); each one was looked at full size and is listed in the report with its tool, file and where it is used. Fails on a generated person, face, product, product screen, logo or scene shown as real.
- [ ] Every word on screen is set from a real, licensed font file. Fails on letters drawn by an image or video model.
- [ ] A real person's face, name or words has their yes. Every music track, sound and stock clip is ours or licensed, with its source and licence written in the paper edit.
- [ ] The film opens on its best moment: the first two seconds show the result, the problem or the strongest true line. Fails on a logo, a title card or a greeting first.
- [ ] It is about one idea and asks for at most one thing. A viewer who has not seen it can say both after one watch (the cold second viewer's answer is quoted in the report).
- [ ] No dead air: a frame-by-frame watch found no run-up, repeat or unplanned pause. Every held moment is in the paper edit. [video/edit.md 5]
- [ ] Freezes and black: `tools/video-check.py` lists every freeze over 0.5 s and every black frame, and each one is a hold the paper edit planned. Fails on any other.
- [ ] Editor, where one was used: the open project was inspected first and written in the paper edit; all work is in a new project or a duplicate timeline and nothing of the owner's edit changed; only one agent worked in it at a time. [video/editor.md 3]
- [ ] Editor, where one was used: every visual change was proved with a rendered frame that was looked at, not a readback; levels the scripting could not set were mixed outside and placed as stems.
- [ ] Every cut point in speech was checked in the sound on both sides, not taken from transcript word times alone.
- [ ] Cuts: no flash frame (a clip shorter than 3 frames that is not planned), no jump cut that is not a stated choice, and no cut mid-word. [video/edit.md 2]
- [ ] Sound: loudness and true peak on each final file meet `video/sound.md` section 4 (-14 LUFS integrated within 1 LU, true peak at or below -2 dBTP), or the owner's written spec named in the paper edit. Fails on a number measured before the final encode, or a sound made in code left in.
- [ ] Sound: dialogue is clear over the music on phone speakers; every cut and edit point has no click (fades of at least 2 frames); gaps are filled with room tone. [video/sound.md checklist]
- [ ] Sound: it was listened to all the way through, once on headphones and once on a phone speaker. Fails if it was only measured.
- [ ] Picture: shots that sit together match in exposure, white balance and skin. Log footage was converted to Rec.709 before any look. No clipped highlights or crushed blacks that were not in the source. [video/picture.md checklist]
- [ ] Words on screen use the project's type and colours from `studio/brand/look.md`, pass contrast on the frame behind them (`tools/contrast.py`, sampled from the lightest part), and sit inside the platform's safe area for every version.
- [ ] Every word on screen stays up long enough to read: 0.3 s per word plus 0.5 s. Fails on any shorter.
- [ ] Captions: every version with speech has captions, checked with `tools/caption-check.py` (at most 2 lines, 42 characters a line, 17 characters a second, at least 0.83 s each, no overlaps), matching the final audio, with speakers named where it is not clear and meaningful sounds described. Fails on a caption file made from a cut that later changed.
- [ ] It works muted: the idea and the ask come across with the sound off.
- [ ] Every deliverable named in the paper edit exists, and `tools/video-check.py --target` passes on each: size, frame rate, codec, colour tags and audio. Each file's length, from the tool's first line, matches the paper edit. Each vertical version was reframed shot by shot, not centre-cropped.
- [ ] The motion checks in `MOTION.md` section 5 were run on anything drawn or animated, with numbers.
- [ ] A contact sheet of each final file was made and looked at in full, and the whole film was watched at full size, with sound and muted.
- [ ] It sounds like the project's voice file in every title, caption and on-screen word. The words passed `tools/scan.py`. Fails on hype words, fake urgency or an em dash.
- [ ] It serves the project's mission. Fails if the film could be posted by any brand unchanged.
- [ ] Nothing was posted, uploaded, sent or spent. The owner has the files, the caption files, the cover frame, and where each goes.
- [ ] The paper edit names its aim from the project's references, and what this film takes from each. One reference is enough when that is all there is. If there are none, the report says so and no reference is invented. A reviewer who has not seen the work put the contact sheet beside the named references and found it holds up and does not look like a template or AI. Fails if the project has references and the aim is empty, if a reference was invented, or if the reviewer found it looks worse and that was neither fixed nor declined with a written reason.
- [ ] A fresh critic scored it with `film/critic.md`, using its lines for a cut. Fails if a line under 4 is neither fixed nor declined with a written reason.
- [ ] A reviewer that has not seen the work checked it against this gate; its blockers are fixed or listed as unverified.
