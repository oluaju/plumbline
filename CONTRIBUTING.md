# Contributing

Plumbline is MIT. A pull request is your agreement that your change is under that licence. See `LICENSE`.

## Bugs and ideas

Open an issue. Say what you ran, what you expected, and what happened. If you do not know a fact, say so. Do not guess it.

## A change

1. Fork the repo and clone your fork.
2. Make a branch. One change per pull request.
3. The map of the repo is in the README, under "What is inside".
4. Run the checks below. Both must pass before you open the pull request.
5. Open a pull request against `main`. Say what changed and how you checked it.

O. reviews and merges. Opening a pull request does not publish it.

## Checks

From the repo root:

```
bash tests/check.sh
claude plugin validate .
```

`tests/check.sh` fails if a required file is missing, a skill name is wrong, our own text contains an em dash, or a file contains a path from your own computer. The seven ECC reviewer files under `agents/` are left out of the em dash check. That exception is in `tests/check.sh`.

`claude plugin validate .` warns that the plugin has no icon. That warning is expected. Any other failure is not.

You need Python 3. Every tool in `tools/` uses the standard library only. `tests/check.sh` runs the video tools on generated clips when `ffmpeg` is installed, and skips that part when it is not.

## Writing

Write like you are texting a smart stranger. No em dashes. No hype. Do not invent numbers, quotes, names or results. Do not add a path from your own machine, a private email, or a client's name.

`/design`, `/build`, `/launch` and `/cut` stay a set. A change to a command belongs in its skill, its role guide, and its gate: `skills/`, `playbook/roles/` and `playbook/gates/`.

If you change a number in a design guide, check it against the ratio or timing that page claims.

## The example

`examples/corner-bakery/` is a made-up bakery. Its facts exist only inside that folder. Do not replace them with a real business.

## Reviewer files

The seven code reviewers are adapted from ECC. See `THIRD-PARTY.md` and `agents/ECC-LICENSE.txt`. The rules block at the top of each file is ours. The checklist under it is theirs. Leave that checklist alone unless updating it from upstream is the point of the pull request, and name the upstream commit.
