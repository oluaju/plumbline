# Optional skills

Nothing on this page is required. The role guides, `CHECKS.md` and the bundled agents are a complete method on their own. If any of the skills below are installed in your Claude setup, a session may use them at the step named, and must say in the report which ran and what each found.

A skill counts as installed only if it shows in the session's skill listing (look for a name that is, or ends in, `:<name>`). If it is not there, skip it without comment beyond step 3's one line.

**Several installed skills fit one step?** Use at most one per step: the first in that row's examples that is installed, unless the owner names another. Results will differ between machines with different skills installed; that is why the report names every skill that ran.

## Rules that settle fights between skills

1. **`START.md` runs the job.** A skill is called at the step named here, and nowhere earlier, even if it asks to run first.
2. **One interview.** A skill's own questions are asked only where the brief, the project's brand files and its mission do not already answer them. Never run two skills' interviews for one job.
3. **Directions.** A new product or a new brand gets three directions and the owner picks. Work that already has a direction gets none unless the owner asks. This overrides any skill that always explores.
4. **The project's brand beats a skill's taste.** Where a skill's rule on type, colour, layout or motion fights the brand files, the brand wins and the waiver is written in the report.
5. **Real pictures, real sound.** No placeholder images in finished work. No AI-generated people or scenes shown as real. Generated pictures follow `RULES.md`, "Generated pictures and words on screen": stand-ins in a direction are labelled, and anything in finished work has the owner's yes for the job, is looked at, and is listed at handover. Words on screen are set in real, licensed fonts, never drawn by a model. A synthesized sound track is a draft, replaced with recorded or licensed sound before delivery.
6. **Finished video is mastered to the levels in `video/sound.md` section 4** (-14 LUFS, true peak at or below -2 dBTP, unless the owner gave a written spec), whatever a rendering or sound skill targets. Some default to a higher peak; set it.
7. **The gate is the playbook's.** A skill's own "done" check is welcome and is not the finish line. `gates/<role>.md` is.
8. **Nothing goes out.** No skill may post, send, schedule, spend, merge, push main or deploy. Where a skill offers to, decline and hand the step to the owner. The one exception is in `RULES.md`: a paid generation tool, after the owner's yes for that job and the number of calls.

## Design

| Step | Kind of skill that helps | Examples of names to look for |
|---|---|---|
| Directions and mockups for a new site or app | a web or app design skill with its own scan and critic | `web-designer-pro`, `app-designer-pro`, `frontend-design` |
| UX rules for the patterns on a screen, at the brief | a UX rules or guidelines skill | `ui-ux-pro-max` |
| What should move and how it feels | a motion or interaction skill | `emil-design-eng` |
| Building web motion | an animation library's own skills | `gsap-core`, `gsap-scrolltrigger`, `gsap-timeline` |
| Polish on a redesign, after the mockup | an audit or polish skill | `impeccable` |
| A poster, cover or single art piece | an art or canvas skill | `canvas-design` |
| A critique of something already built | a critique skill, run by a fresh agent | `design:design-critique` |
| Accessibility | an accessibility review skill | `design:accessibility-review` |
| Directions from a design generator | a paid generator; ask the owner before each job's calls | `juice` |

A design skill's own palettes, font pairings and "design system" output are used only for a project with no look yet, and named as one input to the three directions.

## Build

| Step | Kind of skill that helps | Examples of names to look for |
|---|---|---|
| Writing the story or spec | a product requirements skill | `product-manager` |
| A bug with an unknown cause | a debugging method skill | `superpowers:systematic-debugging` |
| Test first | a test-driven development skill | `superpowers:test-driven-development` |
| Planning and running a large change | planning and execution skills | `superpowers:writing-plans`, `superpowers:executing-plans` |
| Review of the diff | a code review command | `/code-review`, `/security-review` |

Skills that merge branches, deploy, run database pushes or set keys are not used. The owner does those.

## Launch

| Step | Kind of skill that helps | Examples of names to look for |
|---|---|---|
| One post, caption, ad or email | a copywriting skill | `closer` |
| Making stiff copy read human | a rewriting skill, as a second read | `the-humanizer` |
| What people are saying about a topic | a social listening skill | `last30days` |
| A film that shows a product | a product film or motion graphics skill | `product-film`, `motion-designer` |
| Sound on a finished animation | a sound design skill using recorded sound | `real-sfx`, `real-sound` |
| Judging audio you cannot hear | a listening tool | `earshot` |
| Free licensed sounds and music | an open audio search skill | `openverse-audio` |
| Code-made video | a video framework's own skill | `remotion-best-practices` |

A copywriting skill's "learn from my chats" or anything that reads other sessions is run only when the owner asks.

## Cut

| Step | Kind of skill that helps | Examples of names to look for |
|---|---|---|
| Transcribing footage for the paper edit | a transcription skill or tool that runs on this machine | `whisper`, `transcribe` |
| Driving an editing program, by the rules in `video/editor.md` | a connection tool or skill for that program | a DaVinci Resolve MCP server, or one for your own editor |
| Making the cut in code from a paper edit | a video framework's own skill | `remotion-best-practices` |
| Sound on a finished cut | a sound design skill using recorded sound | `real-sfx`, `real-sound` |
| Judging audio you cannot hear | a listening tool | `earshot` |
| Free licensed music and effects | an open audio search skill | `openverse-audio` |
| Words in titles and the posting caption | a copywriting skill, then a rewriting skill as a second read | `closer`, `the-humanizer` |

Footage, transcripts and faces stay on this machine unless the owner says yes to a named service. A skill that would upload footage to transcribe or "enhance" it waits for that yes. A skill that generates faces, voices or footage is not used for finished work (rule 5).
