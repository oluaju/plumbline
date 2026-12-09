---
name: cut
description: "Start a video edit: load the project's voice, look, audience and past corrections, log the footage, write a paper edit with an aim, cut, mix, grade and caption it, pass the cut gate and get a fresh review before reporting. Use when the user types /cut, or asks to edit, cut, trim, recut, caption, grade or mix real footage into a reel, short, interview, recap, tutorial, testimonial or film."
---

# Cut

Role: **cut**.

The playbook is in this plugin, two folders up from this skill's base directory: `<base directory>/../../playbook/`. Every path below that starts with `playbook/` means that folder.

Read `playbook/START.md` and follow it exactly, with this role and the user's ask. Everything after the command is the ask; if nothing follows, the ask is empty.

Do not cut anything before step 3 of `START.md` is done. Never change or delete the owner's source footage: every edit reads from it and writes somewhere new.

This command is the user's instruction. It runs the job, and it outranks any other skill that asks to run first. Other skills are used only at the steps `playbook/OPTIONAL-SKILLS.md` names, and only if they are installed. None is required.
