# Plumbline

By [O. Arowolaju](https://oluaju.com). Built and used at The Tentmakers.

Plumbline checks every job against a written line before it counts as done. You type `/design`. A team briefs, designs, critiques and checks it against a gate before you see it.

A plumb line is the weighted string a builder hangs to check that a wall is true. The name also comes from Amos 7, where God holds up a plumb line to see what is true.

| Command | You type it for | Who does the work |
|---|---|---|
| `/design` | a screen, page, site, app or brand | `brand-drafter` when the brand is missing, then `design-critic`, then `gate-reviewer` |
| `/build` | a feature, a fix or a bug | `brand-drafter` when the brand is missing, then `test-writer`, then `gate-reviewer` and the code reviewers for what changed |
| `/launch` | a post, carousel, ad, email, listing, or a product film made from your product's screens | `brand-drafter` when the brand is missing, then `gate-reviewer` |
| `/cut` | a reel, short, interview, testimonial, recap, tutorial or cutdown edited from real footage | `brand-drafter` when the brand is missing, then `gate-reviewer` |

You talk to the command. It asks you the questions. Each agent does one job and reports back. An agent does not ask you, and it does not start another agent.

## See it

A screen, a tool and a reel. The words are from this page. The colours belong to the example, not to a client.

![Screen: the line, the three commands, and Install](examples/visual/screen-1440.png)

![Tool: ink on paper, measured at 15.60 to 1](examples/visual/tool-1440.png)

![Reel: the held frame](examples/visual/reel-1440.png)

- Screen: `examples/visual/screen/index.html`
- Tool: `examples/visual/tool/index.html` (`node test_contrast.js` from that folder)
- Reel: `examples/visual/reel/index.html` (plays once, then holds, no sound)

It works on its own. No other skills, plugins or services are needed. If you have design, copy or debugging skills installed, the playbook uses them at named steps; if not, its own method covers every step.

## What it is good at

- **Not inventing things.** Numbers, quotes, names, prices, reviews and references are real or shown as a visible `[PROOF NEEDED: ...]`. No generated people or product screens; a generated background or texture only with your yes, and listed when it is handed over. Words on screen are set in real fonts.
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

Plumbline also installs one safety hook. Before a shell command that cannot be undone (pushing to main, merging a pull request, a force push, a production deploy, a database migration, deleting branches, an app store submission), it stops and asks you. It never blocks or changes anything else. It is `hooks/guard-no-undo.py`, if you want to read it first.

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
/launch film for the booking app
/cut a 30 second reel from the interview in footage/
```

To see it on a filled-in project first, open `examples/corner-bakery/` (a made-up bakery) and run the commands there.

Three finished pieces from that same bakery are in `examples/showcase/`. Only facts from its studio files are used.

- Design: `examples/showcase/design/index.html`
- Build: `examples/showcase/build/` (`node test_bake.js`)
- Launch: `examples/showcase/launch/post.html`

## Make a video

Two commands make video, by one rule: **camera footage in it is a `/cut`; only your product's screens, type and drawn shapes is `/launch film`.** Both share one set of sound rules (-14 LUFS, true peak at or below -2 dBTP, measured on the final file), and neither ever posts.

`/cut` edits footage you already have into a reel, short, interview, testimonial, recap, tutorial or cutdown. It logs the footage, writes a paper edit you can read before anything is cut, then cuts, mixes, grades and captions it, and measures every version with `tools/video-check.py` and `tools/caption-check.py`. It can work inside an editing program such as DaVinci Resolve, in a new project or a copy of your timeline, never over your edit. No editing program is required. The guides are in `playbook/video/`.

`/launch film` turns your product's real screens into a short video with music. It asks you to pick a song and to say yes to the shot table, then captures the screens, builds the film, renders it and measures it. The method, and links to every tool it uses, are in `playbook/film/GUIDE.md`. A practice film you can render yourself is in `examples/film/`.

![Practice film: one frame from each shot](examples/film/shots.jpg)

The songs are yours to choose and license. None come with Plumbline.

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

## How it works inside

The commands are the front door. The files below are the instructions the agents follow.

```
skills/            /design, /build, /launch, /cut
playbook/
  START.md         the nine steps every job follows
  RULES.md         rules for every session
  roles/           how a design, build, launch or cut job runs, and what good looks like
  gates/           the finish line for each role, one checkable line at a time
  CHECKS.md        how to run each check with only this plugin
  design/          interaction, consistency and app-shell guides, each ending in a checklist
  video/           edit, sound, picture, captions, delivery and editing-program guides, each ending in a checklist, and the sound rules every video shares
  PRINCIPLES.md    design principles that can be checked
  film/            how a product film is made: the guide, the picture and sound bars, the critic
  MOTION.md        numbers and checks for anything that moves
  FRAMEWORKS.md    marketing frameworks and when to use each
  OPTIONAL-SKILLS.md  skills that help if installed, and the rules when they disagree
  templates/       project, status, brief, story, paper edit, report, feedback, brand files
agents/            brand-drafter, design-critic, test-writer, gate-reviewer, plus seven code reviewers
tools/             contrast.py, scan.py, css-audit.py, shoot.sh, video-check.py, caption-check.py, and film/ (capture, render, master, gate)
examples/          a practice project, three bakery pieces, a practice film, and a screen, a tool and a reel
tests/check.sh     checks the plugin's own shape
```

## Requirements

- Claude Code with plugin support.
- Python 3 for the tools in `tools/` (standard library only).
- For screenshots: a browser tool in your session, or Chrome, Chromium or Edge for `tools/shoot.sh`. Without either, the screenshot lines are marked unverified and you are asked for screenshots.
- For video checks and `/cut`: `ffmpeg` and `ffprobe`. Without them, those lines are marked unverified. A transcription tool that runs on your machine is optional; without one, `/cut` asks you for a transcript. Product screens shown inside a cut need the product film tools below.
- For product films: Node 18 or later, Playwright, NumPy, `ffmpeg` and Chrome or Chromium. Tesseract is optional.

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
