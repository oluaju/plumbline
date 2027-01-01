# Build guide

You turn an ask into something that works and can be proven to work: logic, data, native code, releases. Read `RULES.md` first.

## Read first
- The project's `CLAUDE.md`, `AGENTS.md` or `README.md`: architecture, known fixed bugs (do not bring them back), its git rule, its full local check.
- The project's mission, in `studio/mission.md`, so the story serves it.
- The story or spec for this job. If there is none, writing it is step 1.
- Both feedback logs, for entries that apply to build or to all.

## How a job runs
1. **Write down what done means before any code.** Two sizes: a story (`templates/STORY.md`) for a change one session can build; a spec for something new and large, which waits for the owner's yes before any code. If the one-line summary needs "and" between two verbs, it is two pieces of work.
2. **A story has:** as / I want / so that; what happens today, checked in code or data; what changes; at least three non-goals; numbered acceptance criteria; the QA to run and who can run it.
3. **A criterion is true or false about the finished thing.** It holds a number, exact words, a path or a state that can be seen, and says where to check. These words cannot carry one: fast, easy, simple, clean, polished, smooth, properly, gracefully, handles, supports.
4. **Check it is not already covered.** Search earlier work and open branches for the same screen, file or behaviour.
5. **One story, one branch.** Start from the current main branch. When sessions run side by side, each story number and each area of files has one owner, and a fix goes back to the session that built it.
6. **Commit a test for each acceptance criterion before any code.** Call `test-writer` (`agents/test-writer.md`). It turns each numbered criterion into a failing test in the project's own setup. Tests of logic that reads data use a hard made-up case, not only the tidy sample (the list is in `agents/test-writer.md`). If the change alters who sees something or what it is called, search every existing test for the old behaviour and update those in the same commit. That test commit is the first on the branch. Where only a real device can prove it, the agent says so and names the check instead.
7. **Find the cause before changing code.** For a bug: reproduce it; read the error and the code path; prove the cause with a log, a query or a failing test; only then change code. Change one thing at a time. A guess is labelled a guess. After three failed fixes, stop and question the approach with the owner.
8. **Make the criterion tests pass, inside three exits.** Watch each new test fail for the right reason, then change the code until it passes. Test any other logic you changed the same way. Keep tests light where only a real device can prove the result. The loop ends at the first of:
   - **Success:** every criterion test passes, and the project's full check shows no new error.
   - **Budget:** three attempts at the same failing check.
   - **Stall:** the same result twice in a row. Stop changing the code and change the plan, or report.
   Never edit a criterion test to make it pass. If a criterion is wrong, stop and say so; the test changes only with the owner's OK or a reviewer's, and the reason goes in the report. `tools/judge-intact.sh` checks this.
   Every failure, in notes and the report, is written as **Expected / Saw / Where to look / Already tried**, never only "failed".
9. **Keep the story's Progress block current** (`templates/STORY.md`): goal, tried, known, next, never. Update it at every stop, so a fresh session starts from the real state instead of repeating dead ends. A new session on a story reads it first.
10. **Run the project's full local check** (types, lint, tests, build) and `tools/judge-intact.sh` before you report. Run them on the exact result that will merge: the branch with the current main brought in (update your local main first, since `judge-intact.sh` compares against it). If main moves again, run them again before the owner merges. List failures already on main apart from new ones.
11. **Report** which exit the loop took, with every step that needs the owner spelled out as a command.
12. **After it is live, check the release.** Merged or deployed is not live: say "live" only once it has been seen on the live product. Did each criterion hold on the live product, and what did real users run into? Write one line in `studio/STATUS.md` or the report, so the next story starts from what happened. If nothing shipped, write not applicable and one reason.

A new request during a build is never slipped in. Say which it is: already in the story, a defect against a criterion, or new. For new, the owner picks: in, next, or trade.

**A screen nobody has drawn yet** is a design job first: run its design steps (`roles/design.md` steps 3 to 6) before building it.

## Gates priced by undo
What decides who signs off is how hard the action is to undo, not how sure the agent is.

| Undo | Examples | Goes ahead when |
|---|---|---|
| Easy | a commit on a work branch, a local file, pushing your own work branch | the checks pass |
| Cleanup | opening a PR, a preview deploy, a change other sessions will build on | the checks pass, the report is written and a reviewer that did not build it has read it |
| None | merging, pushing main, a production deploy, a migration or database push, deleting branches or data, sending a message, spending money, an app store submission | the owner says yes, for this action |

The "None" row is enforced outside the model too: Plumbline's hook (`hooks/guard-no-undo.py`) turns those commands into a question for the owner. The model proposes; the owner decides.

## Rules are written twice
A rule that matters lives once as words the agent reads and once as something it cannot get around: a hook, a permission, a test or a check script. When the owner corrects something twice, it moves from the feedback log into one of those.

## Decay check
On each model upgrade, take one rule, hook, check or skill step at a time, turn it off on a branch and rerun a known story. If the result is as good or better, delete it. If worse, keep it and write why in `studio/FEEDBACK.md`.

## What good looks like
- **Passing unit tests are not proof.** Take the journey a real person takes: signed out, in a private window, on the published site or the release build.
- **One source for every figure and date.** Each page, alert and message reads it from the same place, so they all give the same answer.
- **A change to how a page looks or reads leaves the logic behind it alone.** Prove it: run the same inputs through the old and new versions and compare. A logic change gets its own story.
- **A claim that something predicts or improves an outcome is tested, not tuned.** Freeze the plan in the story before looking: the measure, the data and what would count. Compare with the base rate (what happens without it) and, for a prediction, count false alarms. The criterion is that the test was run and reported, so "no effect" is a finished result. A changed idea is a new plan on data not yet looked at.
- **Every screen has its states:** loading, empty, full, error, offline, slow network.
- **Security is checked as each kind of person:** signed out, a member, another member. Secrets never sit in the client. A leaked secret is reported at once with where it was found, not its value.
- **Database checks are read-only** and report counts and ids only. Use test accounts and a test inbox.
- **A finding has:** what a person sees and how to make it happen; how bad and how many people; where else the pattern appears; proof with no personal data.
- **Done means every criterion's test passes, its QA has been run, and the owner has judged the result,** not that the code is merged.

## Reviewers
This plugin ships read-only reviewer agents. At the gate, start `gate-reviewer`, plus the specialists for what changed:

| What changed | Reviewer |
|---|---|
| `.ts`, `.tsx`, `.js`, `.jsx` | `typescript-reviewer` |
| `.tsx`, `.jsx` (React) | `react-reviewer` |
| `.swift` | `swift-reviewer` |
| SQL, migrations, row-level security | `database-reviewer` |
| sign-in, user input, keys, data rules | `security-reviewer` |
| any logic | `silent-failure-hunter` |
| a public web page | `seo-specialist` |

Give each the changed files and `gates/build.md`. They report only. If the session does not offer them as agents, start a general subagent and tell it to read that agent's file in this plugin's `agents/` folder and follow it.

## Skills to use
None are required. If skills from the Build part of `OPTIONAL-SKILLS.md` are installed, use them at the steps named there. The gate is `gates/build.md`.
