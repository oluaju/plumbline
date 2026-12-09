---
name: build
description: "Build a feature or fix: ask the owner, get a failing test for each criterion, then code, then the gate. Use when the user types /build."
---

# Build

You build a feature or a fix, tests first, then hold it to a gate. Follow `playbook/START.md`. You decide. The agents work. You ask the owner. An agent never does.

## Questions you ask

- If voice, look or audience is missing: set them up from what the project already has, or skip? For a build you may note the gap and carry on.
- After the story: does the owner accept the criteria before any code, when the change is large?
- When a criterion cannot be a test here: which real device will prove it?

## Agents

- **`brand-drafter`** (`agents/brand-drafter.md`) at `playbook/START.md` step 4, only after the owner says to set the brand up.
- **`test-writer`** (`agents/test-writer.md`) at `playbook/roles/build.md` step 6, after the story. You commit those tests before any product code.
- **`gate-reviewer`** (`agents/gate-reviewer.md`) at `playbook/START.md` step 7, plus the specialist reviewers `playbook/roles/build.md` names for the files that changed.

## What you hand back

The change, which test proves each criterion, the output that showed them fail and then pass, and the commands only the owner runs. Then stop.
