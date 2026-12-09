# Plumbline

By [O. Arowolaju](https://oluaju.com). Built and used at The Tentmakers.

A plumb line is the weighted string a builder hangs to check that a wall is true. Plumbline does that for your work: every job is checked against a written line before it counts as done. The name also comes from Amos 7, where God holds up a plumb line to see what is true.

Four commands for Claude Code that run design, engineering, marketing and video work the way a careful studio does:

- **`/design`** for screens, pages, sites, apps, components, posters and brands.
- **`/build`** for features, fixes and bugs in apps, sites, tools and backends.
- **`/launch`** for posts, carousels, video, ads, emails, listings and launch content.
- **`/cut`** for editing real footage: reels, shorts, interviews, testimonials, recaps, tutorials and cutdowns, with sound, colour, captions and every version to its spec.

Every job follows the same nine steps: find the project, read its brand and past corrections, say what was loaded, fill any missing brand files from real material, write a brief with a clear finish line, do the work, pass a written gate, get a review from an agent that has not seen the work, and report. Then stop.

It works on its own. No other skills, plugins or services are needed. If you have design, copy or debugging skills installed, the playbook uses them at named steps; if not, its own method covers every step.

## What it is good at

- **Not inventing things.** Numbers, quotes, names, prices, reviews and references are real or shown as a visible `[PROOF NEEDED: ...]`.
- **Craft you can check.** Guides for motion and feedback, type and spacing, components and colour, and app shells, each with a yes/no checklist an agent can run, plus a CSS audit that finds stray sizes, colours and timings.
- **Video edited like an editor would.** Guides for story and the cut, sound, colour, captions and delivery, each ending in a checklist, and two tools that measure the render: specs, freezes, black and flash frames, loudness and true peak, and caption length and reading speed.
- **Holding to your brand.** Your colours, type, voice and mission win over any skill's taste. A change goes in a conflict table and waits for you.
- **Remembering corrections.** When you correct it, it writes your words to a feedback log, and every later session reads it.
- **Finishing.** Each job writes what done means before starting, checks it against a gate, and stops when it is met. No endless rebuild loops.
- **Never going live by itself.** It never pushes to main, merges, deploys, posts, sends or spends. It tells you what is ready and you decide.

## Install

Open Claude Code in the project you want to work on, and run:

```
/plugin marketplace add oluaju/plumbline
/plugin install plumbline@plumbline
```

The install command opens the plugin panel. Choose a scope. "Install for you" turns `/design`, `/build`, `/launch` and `/cut` on in every project on this machine. Start a new session after that, so the commands load.

From a terminal, the same two steps install it for you and skip the panel:

```
claude plugin marketplace add oluaju/plumbline
claude plugin install plumbline@plumbline
```

To use a copy already on your machine, add that folder. A relative path must start with `./`. A bare name is read as a GitHub repo.

```
/plugin marketplace add /path/to/plumbline
/plugin install plumbline@plumbline
```

## First run

In any project folder:

```
/design dry run
```

The session says what it found and stops. On your first real job in a new project (any ask other than `dry run`), it sees there is no `studio/` folder yet, offers to set one up from the templates, and fills it only from real material: your live site, your documents, or what you tell it. Then:

```
/design the pricing page
/build add a password reset email
/launch a post for the new menu
/cut a 30 second reel from the interview in footage/
```

To see it on a filled-in project first, open `examples/corner-bakery/` (a made-up bakery) and run the commands there.

Three finished pieces from that same bakery are in `examples/showcase/`. Only facts from its studio files are used.

- Design: `examples/showcase/design/index.html`
- Build: `examples/showcase/build/` (`node test_bake.js`)
- Launch: `examples/showcase/launch/post.html`

## What it creates in your project

```
studio/
  PROJECT.md        what the project is, who decides, where the code lives, the git rule
  STATUS.md         now, next, blocked, waiting on the owner
  FEEDBACK.md       your corrections for this project, in your words
  mission.md        the mission, with its status (never written for you)
  brand/            voice, look, audience, positioning, references and winners
  briefs/           one brief, story or paper edit per job
  design/           mockups and screenshots
```

Corrections that hold across all your projects go to `~/.claude/studio/FEEDBACK.md`.

## What is inside

```
skills/            /design, /build, /launch, /cut
playbook/
  START.md         the nine steps every job follows
  RULES.md         rules for every session
  roles/           how a design, build, launch or cut job runs, and what good looks like
  gates/           the finish line for each role, one checkable line at a time
  CHECKS.md        how to run each check with only this plugin
  design/          interaction, consistency and app-shell guides, each ending in a checklist
  video/           edit, sound, picture, captions and delivery guides, each ending in a checklist
  PRINCIPLES.md    design principles that can be checked
  MOTION.md        numbers and checks for anything that moves
  FRAMEWORKS.md    marketing frameworks and when to use each
  OPTIONAL-SKILLS.md  skills that help if installed, and the rules when they disagree
  templates/       project, status, brief, story, paper edit, report, feedback, brand files
agents/            gate-reviewer plus seven read-only code reviewers
tools/             contrast.py, scan.py, css-audit.py, shoot.sh, video-check.py, caption-check.py
examples/          a practice project, plus three finished pieces
tests/check.sh     checks the plugin's own shape
```

## Requirements

- Claude Code with plugin support.
- Python 3 for the tools in `tools/` (standard library only).
- For screenshots: a browser tool in your session, or Chrome, Chromium or Edge for `tools/shoot.sh`. Without either, the screenshot lines are marked unverified and you are asked for screenshots.
- For video checks and `/cut`: `ffmpeg` and `ffprobe`. Without them, those lines are marked unverified.

## Words it uses

- **The owner** is whoever decides and approves: you, or the client you name in `studio/PROJECT.md`.
- **The project** is the folder the work belongs to.
- **Unverified** means a check could not be run. It is never reported as passed.

## Credits

See `THIRD-PARTY.md`. The seven code reviewer agents are adapted from ECC (MIT). The design principles, motion numbers, video guides and marketing frameworks are summarised in our own words, with each source named in its file.

## More

New tools, and why I build them: [oluaju.com](https://oluaju.com).

## Contributing

See `CONTRIBUTING.md`.

## Licence

MIT. See `LICENSE`.
