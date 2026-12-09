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
5. **One story, one branch.** Start from the current main branch.
6. **Commit a test for each acceptance criterion before any code.** Call `test-writer` (`agents/test-writer.md`). It turns each numbered criterion into a failing test in the project's own setup. That test commit is the first on the branch. Where only a real device can prove it, the agent says so and names the check instead.
7. **Find the cause before changing code.** For a bug: reproduce it; read the error and the code path; prove the cause with a log, a query or a failing test; only then change code. Change one thing at a time. A guess is labelled a guess. After three failed fixes, stop and question the approach with the owner.
8. **Make the criterion tests pass.** Watch each new test fail for the right reason, then change the code until it passes. Test any other logic you changed the same way. Keep tests light where only a real device can prove the result.
9. **Run the project's full local check** (types, lint, tests, build) before you report.
10. **Report** with every step that needs the owner spelled out as a command.
11. **After it is live, check the release.** Did each criterion hold on the live product, and what did real users run into? Write one line in `studio/STATUS.md` or the report, so the next story starts from what happened. If nothing shipped, write not applicable and one reason.

A new request during a build is never slipped in. Say which it is: already in the story, a defect against a criterion, or new. For new, the owner picks: in, next, or trade.

**A screen nobody has drawn yet** is a design job first: run its design steps (`roles/design.md` steps 3 to 6) before building it.

## What good looks like
- **Passing unit tests are not proof.** Take the journey a real person takes: signed out, in a private window, on the published site or the release build.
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
