# Working in an editing program

How to work when a cut is made inside an editing program, whether through its scripting, a connection tool, or by hand for the owner. DaVinci Resolve is one example; Premiere Pro, Final Cut Pro or any other works the same way. None is required: a cut can be made with `ffmpeg` alone. Read this at `roles/cut.md` step 5, before opening the program, and run its checklist (section 3) before the gate.

## 1. Before touching anything

- **Look first.** Inspect what is open: the project, its timelines and which one is current, the media, the render queue, and whether anything is unsaved. Write what you found in the paper edit.
- **Stop if the owner is working in it.** Unsaved changes, or a project the owner has open right now: ask before going on.
- **One agent in the editor at a time.** Two sessions or two connections in one project overwrite each other's work. Check that nobody else is working in it, and hand over in plain words when you stop.
- **Allow only the tools the job needs.** A connection tool that can run any code on the machine is not used without the owner's yes for that job.

## 2. While working

- **Never over the owner's edit.** Work in a new project, or in a duplicate of their timeline named so it is clearly yours (for example `<timeline> agent <date>`). Do not delete, move or replace their clips, timelines, bins, grades or render settings, and do not change an existing project's settings (frame rate, size, colour management).
- **Set sound levels where they can be checked.** If the program's scripting cannot set clip levels, fades or ducking, do not guess and do not leave it to the default. Mix outside the program (with `ffmpeg` or an audio tool), print the mix into stems (dialogue, music, effects; WAV, 48 kHz), and place the stems on the timeline at unity gain. The levels rule is `video/sound.md` section 4, measured on the final render.
- **Prove a visual change with a rendered frame.** After changing a title, a grade, a reframe or any picture, render or export a still of that frame and look at it. The program saying a property is set (a readback) is not proof that the picture changed.
- **Do not cut on transcript word times alone.** Word times from a transcript drift and skip breaths. Check the sound on both sides of every cut point, by listening or by looking at the waveform, and leave the air `video/edit.md` section 2 asks for.
- **Render to files,** from the duplicate timeline, to the specs in `video/delivery.md`. Then check the render with `tools/video-check.py`, never the timeline.

## 3. Editor checklist

1. Was the open project inspected first, and what was found written in the paper edit?
2. Was all work done in a new project or a duplicate timeline, with nothing of the owner's edit changed?
3. Was only one agent working in the program at a time?
4. Were levels the scripting could not set mixed outside and placed as stems?
5. Was every visual change proved with a rendered frame that was looked at?
6. Was every cut point checked in the sound, not taken from transcript times alone?
7. Is the project saved, and does the report name the timeline and files that were made?
