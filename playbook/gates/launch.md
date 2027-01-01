# Launch gate

> A launch job is not done until every line is true. A line you could not check is reported as unverified. A line that cannot apply to this job (no motion, no input field, a single static page) is reported as not applicable, with one reason.

- [ ] Every fact, number, name and quote traces to a named source. Fails on any claim with no source.
- [ ] For client work, the client's live site was re-read today and the piece agrees with it.
- [ ] No invented review, result, person or testimony. A real person's name, face or words has their yes.
- [ ] No AI-generated people or scenes. Every picture is real work, a real screen, a real photo, stock the owner has said yes to, or a generated image the next line allows.
- [ ] Generated pictures: none, or only what `RULES.md` "Generated pictures and words on screen" allows, with the owner's yes for this job written in the brief (and for paid calls, the number and cost); each one was looked at full size and is listed in the report with its tool, file and where it is used. Fails on a generated person, face, product, product screen, logo or scene shown as real.
- [ ] Every word on screen or on the page is set from a real, licensed font file. Fails on letters drawn by an image or video model.
- [ ] It sounds like the project's voice file. Fails on hype words, fake urgency or an em dash.
- [ ] A plain-language pass was run and a cold second reader read it.
- [ ] The words passed the copy scan in `CHECKS.md` section 3 (`tools/scan.py`), and fit the platform's current limits. Fails if a flagged line is left with no written reason.
- [ ] It serves the project's mission. Fails if the piece could be posted by any brand unchanged.
- [ ] Stills and slides: a reader who has not seen it gets the idea in five seconds, in the reading order intended, and every element has a job. [PRINCIPLES 1, 4, 6]
- [ ] Where the brief names a framework, the piece passes that framework's check in `FRAMEWORKS.md`. Fails if a framework's clash note was ignored (fake urgency, invented results, spend without the owner's OK).
- [ ] It is about one idea and asks for one thing. Fails if the ask is unclear or there are two.
- [ ] The idea is in the piece itself. Fails if it is a bare link.
- [ ] No engagement bait. Fails on a fake curiosity hook or a question added at the end only to draw replies.
- [ ] The call to action is one the owner has approved for this project.
- [ ] It is the right size and length for where it will be posted, and was looked at at full size.
- [ ] Quoted text is exact, with its source. A quoted book or scripture names its edition or translation.
- [ ] Video: cuts land on the timing file, and every word on screen stays up long enough to read (0.3 s per word plus 0.5 s).
- [ ] Video: the motion checks in `MOTION.md` section 5 were run and reported with numbers: every freeze is a planned hold, the loop seam is clean, the hero meets its minimum size, and loudness is -14 LUFS with true peak at or below -2 dBTP on the final encoded file. Fails on any unplanned freeze or a peak measured only before encoding.
- [ ] Video: it works muted. Every sound is ours or licensed, with its source written down.
- [ ] Product film: the owner said yes to the song and to the shot table before the build, `tools/film/gate.py` passed with sound and muted on the final file, and the critic in `film/critic.md` gave no line under 4 that was neither fixed nor declined with a written reason. Fails if the sound is still a draft made in code.
- [ ] Nothing was posted, sent, uploaded or spent. The owner has the file, the caption and where it goes.
- [ ] The brief names its aim from the project's references, and what this piece takes from each. One reference is enough when that is all there is. If there are none, the report says so and no reference is invented. A reviewer who has not seen the work put it beside the named references and found it holds up and does not look like a template or AI. Fails if the project has references and the aim is empty, if a reference was invented, or if the reviewer found it looks worse and that was neither fixed nor declined with a written reason. The comparison is not applicable when there is no reference to open.
- [ ] A fresh critic scored it. Fails if a blocker is neither fixed nor declined with a written reason.
- [ ] A reviewer that has not seen the work checked it against this gate; its blockers are fixed or listed as unverified.
