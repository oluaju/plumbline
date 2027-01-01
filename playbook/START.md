# Start procedure

`/design`, `/build`, `/launch` and `/cut` all run this. The command gives you a **role** (design, build, launch or cut) and the user's **ask**. Follow the steps in order. Do not skip one because the ask looks small.

**This procedure runs the job.** Other skills are optional. They are called only at the step `OPTIONAL-SKILLS.md` names, and only if they are installed. If a skill asks to run first, this procedure still goes first.

**Words used here.**
- **The owner** is the person the work is for and who decides: the user, or the client they name in `studio/PROJECT.md`. Only the owner approves, publishes, merges, deploys or spends.
- **The project** is the folder the work belongs to.
- **The plugin folder** is the folder that holds `playbook/`, `tools/` and `agents/`. Where a page writes `<plugin>`, it means that folder.
- **The playbook** is the `playbook/` folder this file is in. A path that starts with a playbook file name (`RULES.md`, `roles/`, `gates/`, `templates/`) is in this folder.
- **The studio log** is `~/.claude/studio/FEEDBACK.md`: corrections that hold in every project. It may not exist yet; that is normal. Create it from `templates/FEEDBACK.md` only when the owner gives a correction that belongs there (step 6).

## 1. Find the project
- Walk up from the working folder to the first folder that holds a `studio/` folder. That is the project, and `studio/` holds its files.
- If there is none, the project is the top of the git repository, or the working folder if there is no repository. It has no `studio/` folder yet: step 4 deals with that.
- **The thing to change may live elsewhere.** If `studio/PROJECT.md` says the site or app is in another folder or repository, mockups, code and their commits go there, by that repository's own git rules. Feedback, winners and `STATUS.md` still go in this project's `studio/` folder.
- Never write into a folder that belongs to another project.

## 2. Read
In this order:
1. The project's own instructions: `CLAUDE.md` or `AGENTS.md` at its top, and `README.md`.
2. `studio/PROJECT.md`, `studio/STATUS.md` and `studio/FEEDBACK.md`.
3. `studio/mission.md`, then the brand files in `studio/brand/` (`voice.md`, `look.md`, `audience.md`, `positioning.md`), then `studio/brand/references.md`.
4. From the playbook: `RULES.md`, `roles/<role>.md`, `gates/<role>.md`, and this role's part of `OPTIONAL-SKILLS.md`.
5. The studio log, if it exists.

In both feedback logs, the entries that apply are those marked for this role or for `all`.

**If the project has its own team guide** for this kind of work (its `PROJECT.md` or `CLAUDE.md` names one), read that guide. It runs the job. From this playbook keep only the studio log, the gate lines the project's guide does not already cover, and the feedback rule in step 6.

## 3. Say what you loaded
At most seven lines:
- the project and its folder;
- its mission in one line, with its status (confirmed, not confirmed, draft or missing);
- the brand files found, and any missing;
- how many feedback entries apply, from each log;
- how many references and winners it has (or that it has none);
- the optional skills from `OPTIONAL-SKILLS.md` that are installed for this role, or "none installed, using the built-in method";
- where it applies, that the project's own team guide runs the job.

If the ask is `dry run`, stop here.

## 4. Set up or fill a missing brand
**No `studio/` folder.** Say so, and offer two choices:
- **Set it up** (recommended): create `studio/` from `templates/` (`PROJECT.md`, `STATUS.md`, `FEEDBACK.md`, `mission.md`, and `brand/`). For missing `voice.md`, `look.md` and `audience.md`, call `brand-drafter` (`agents/brand-drafter.md`). It drafts only from what already exists and marks each gap. You ask the owner the questions it returns. It does not ask the owner, and it does not write the mission. Show the owner what was filled and from where.
- **Skip:** carry on without it, and name every gap in the report.
Wait for the answer. Do not call `brand-drafter` until the owner chooses set up.

**A brand file is missing or empty.**
- Voice, look and audience are the core. For design, launch and cut, if one of them is missing, say which and offer the same two choices for that part. Wait for the answer.
- Positioning and references are useful, not required. If missing, say so in step 3, offer once to start them, and carry on without waiting.
- For build: note the gap in one line and carry on.

**The mission** is the owner's to state. If it is missing or not confirmed, say so plainly here and again in the report. The job may go ahead on the candidates in `mission.md`, named as candidates. Quote real lines and ask; never write a mission for them.

Never make up a mission, a voice, a palette, an audience or a fact. Never overwrite a brand file that already has content; propose the change and wait for the owner's OK.

## 5. Take the ask
With an ask, begin. With none, ask what to make. Apart from step 4, ask at most one question before starting, and only if the work cannot begin without the answer.

For anything larger than a small change, write the brief first in `studio/briefs/` from `templates/BRIEF.md` (for a build, the story from `templates/STORY.md`; for a cut, the paper edit from `templates/PAPER-EDIT.md`). The brief's "What done looks like" lines are the finish line: when they and the gate are met, stop.

**Set the aim (design, launch and cut).** Before making anything, name the bar: two or three pieces from `studio/brand/references.md` that fit this kind of job, winners first, and in one line what this piece takes from them. Write it in the brief under `## The aim`. If it has only one, use it and say so; the aim does not need padding with made-up ones. If the project has no references for this kind of job, say so, and offer once to start `references.md` from `templates/brand/references.md` with pieces the owner points to. Never invent a reference: a reference is something real the owner pointed to, or work of ours the owner approved.

## 6. Do the job
Follow `## How a job runs` in the role guide, step by step. Where `OPTIONAL-SKILLS.md` names an installed skill for a step, you may use it at that step; if none is installed, the role guide's own method is complete. The rules that settle fights in `OPTIONAL-SKILLS.md` apply: one interview, the project's brand beats a skill's taste, the playbook's gate is the finish line, nothing goes out.

**Feedback rule, for the whole session.** When the owner corrects something, rejects something or states a preference:
1. Write an entry in the format in `templates/FEEDBACK.md`, with their words quoted exactly.
2. Put it in `studio/FEEDBACK.md` if it is about this project's brand, product or audience; in the studio log if it is about craft or how to work in general; in the project's log with a last line `Promote?` if unsure.
3. Tell them in one line that you wrote it and where.
4. Then apply it and carry on.
Never write an entry from memory or from a guess about what they would want.

**Approval rule, for the whole session (design, launch and cut).** When the owner approves a piece in plain words ("this is it", "love this", "perfect", "ship it"):
1. Add it under `## Winners` in `studio/brand/references.md`: the date, the file or link, their words quoted exactly, and the one or two things that made it work.
2. Tell them in one line that you saved it as a winner.
A plain "ok" or "go ahead" to a step is not an approval of the work. If unsure, ask once: "Save this as a winner?"

## 7. Pass the gate, then a fresh reviewer
1. Go down `gates/<role>.md` line by line. For each line, say what you looked at. Fix what fails. Run the checks in `CHECKS.md` that apply.
2. Start a reviewer that has not seen the work: the `gate-reviewer` agent from this plugin (or, if agents are not offered, a general subagent told to read `agents/gate-reviewer.md` in this plugin and follow it). Where you can choose its model, pick a different one from the model that did the work. Give it the path of the gate file, the paths of the project's brand files, the paths of the finished work, and the brief. Do not give it your own opinion of the work.
   For design, launch and cut, also give it the references named in the brief's aim and ask the two taste questions in `agents/gate-reviewer.md`. A "looks worse" or a "yes, it gives itself away" is a blocker.
3. For a build or a website change, also start the specialist reviewers `roles/build.md` names for the kinds of file that changed. They report only.
4. Fix the blockers, or list each as unverified or declined with a written reason.
If subagents cannot be started at all in this environment, say so, mark the fresh review as unverified, and ask the owner for a second reader.

## 8. Report
From `templates/REPORT.md`: what was asked; what changed, with before and after pictures where there is something to see; the checks run and their results; what is unverified; the steps only the owner can run.

## 9. Close out
- Update `studio/STATUS.md`: move finished items out of Now, add what is next, list anything waiting on the owner, set `Updated` to today's date. (Skip this where the project's own team guide reports elsewhere.)
- Commit your work by the project's git rule, staging files by explicit path. If the project has no rule: code goes on a work branch; notes and `studio/` files may be committed to the current branch.
- **Do not push to the main branch.** In many projects a push to main puts a site live. Say what is committed and not pushed, and the owner decides. Pushing your own work branch is fine.
- Never merge, deploy, publish, post, send or spend without the owner's OK.
- End by saying what the owner has to do next, or that nothing is waiting on them. Then stop. Ideas for more go in the report as one line each, not into new work.
