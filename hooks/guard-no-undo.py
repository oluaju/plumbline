#!/usr/bin/env python3
"""PreToolUse hook for Bash: ask the owner before any action that cannot be undone.

Covers: a git push that would reach main or master, force pushes, deleting remote or
local branches, git reset --hard, git clean -f, merging a pull request, production
deploys (Vercel, Netlify, Fly, Firebase), database pushes, resets and migrations
(Supabase, Prisma, Drizzle), and app store submissions (EAS, fastlane).

Part of Plumbline, by O. Arowolaju (oluaju.com). MIT licence. It never blocks outright and
never changes a command. It only turns such an action into a question.
Silent (exit 0, no output) for every other command.
Run with --cursor to speak Cursor's beforeShellExecution hook format instead.
"""
import json, os, re, shlex, subprocess, sys

PROTECTED = {"main", "master"}

CURSOR = "--cursor" in sys.argv

def ask(reason):
    if CURSOR:
        print(json.dumps({"permission": "ask", "userMessage": reason, "agentMessage": reason,
                          "user_message": reason, "agent_message": reason}))
    else:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": reason}}))
    sys.exit(0)

RUNNERS = {"npx", "bunx", "pnpx", "dlx"}

def no_undo(words):
    """Return a reason if this simple command cannot be undone, else None."""
    w = list(words)
    while w and (w[0] in RUNNERS or w[0] in ("pnpm", "yarn") and len(w) > 1 and w[1] == "dlx"):
        w = w[2:] if w[0] in ("pnpm", "yarn") else w[1:]
    while w and w[0].startswith("-"):
        w = w[1:]
    if not w:
        return None
    tool, rest = os.path.basename(w[0]), w[1:]
    joined = " ".join(rest)
    UNDO = "It cannot be undone. The owner signs off on actions that cannot be undone."
    if tool == "gh" and rest[:2] == ["pr", "merge"]:
        return "This merges a pull request. " + UNDO
    if tool == "git":
        while rest and rest[0].startswith("-"):  # git's own options before the subcommand
            rest = rest[2:] if rest[0] in ("-C", "-c", "--git-dir", "--work-tree") else rest[1:]
        sub = [a for a in rest if not a.startswith("-")]
        flags = [a for a in rest if a.startswith("-")]
        if sub[:1] == ["push"]:
            if any(f in ("-f", "--force") or f.startswith("--force-with-lease") for f in flags):
                return "This force-pushes and can overwrite work on the remote. " + UNDO
            if "--delete" in flags or "-d" in flags or any(a.startswith(":") for a in sub[2:]):
                return "This deletes a branch on the remote. " + UNDO
        if sub[:1] == ["branch"] and ("-D" in flags or "--delete" in flags and "--force" in flags):
            return "This force-deletes a branch. " + UNDO
        if sub[:1] == ["reset"] and "--hard" in flags:
            return "git reset --hard throws away uncommitted work. " + UNDO
        if sub[:1] == ["clean"] and any(f.startswith("-") and "f" in f.lstrip("-") for f in flags):
            return "git clean deletes untracked files. " + UNDO
    if tool == "vercel" and ("--prod" in rest or "promote" in rest[:1]):
        return "This deploys to production on Vercel. " + UNDO
    if tool == "netlify" and rest[:1] == ["deploy"] and "--prod" in rest:
        return "This deploys to production on Netlify. " + UNDO
    if tool in ("fly", "flyctl") and rest[:1] == ["deploy"]:
        return "This deploys on Fly. " + UNDO
    if tool == "firebase" and rest[:1] == ["deploy"]:
        return "This deploys on Firebase. " + UNDO
    if tool == "supabase" and (rest[:2] in (["db", "push"], ["db", "reset"], ["migration", "up"], ["migration", "repair"]) or rest[:2] == ["functions", "deploy"]):
        return "This changes a Supabase database or deploys its functions. " + UNDO
    if tool == "prisma" and (rest[:2] in (["migrate", "deploy"], ["migrate", "reset"], ["db", "push"])):
        return "This changes a database through Prisma. " + UNDO
    if tool == "drizzle-kit" and rest[:1] in (["push"], ["migrate"], ["drop"]):
        return "This changes a database through Drizzle. " + UNDO
    if tool == "eas" and rest[:1] in (["submit"], ["update"]):
        return "This sends a build to the app stores or to users' phones. " + UNDO
    if tool == "fastlane" and any(a in joined for a in ("deliver", "upload_to_app_store", "supply", "release", "pilot")):
        return "This sends a build to an app store. " + UNDO
    return None

def current_branch(directory):
    try:
        out = subprocess.run(["git", "-C", directory, "branch", "--show-current"],
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip() if out.returncode == 0 else None
    except Exception:
        return None

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    cmd = (data.get("tool_input") or {}).get("command") or data.get("command") or ""
    cwd = data.get("cwd") or os.getcwd()

    # look at each simple command in a chain: a && b ; c | d
    for part in re.split(r"&&|\|\||;|\||\n", cmd):
        try:
            words = shlex.split(part, comments=True)
        except ValueError:
            words = part.split()
        # track a leading "cd <dir>" in the chain
        if words[:1] == ["cd"] and len(words) > 1:
            cwd = os.path.join(cwd, os.path.expanduser(words[1]))
            continue
        # skip env assignments such as SKIP_PUSH_CHECKS=1
        while words and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", words[0]):
            words = words[1:]
        reason = no_undo(words)
        if reason:
            ask(reason)
        if not words or os.path.basename(words[0]) != "git":
            continue
        directory, i = cwd, 1
        while i < len(words) and words[i].startswith("-"):
            if words[i] == "-C" and i + 1 < len(words):
                directory = os.path.join(cwd, os.path.expanduser(words[i + 1])); i += 2
            elif words[i] in ("-c", "--git-dir", "--work-tree") and i + 1 < len(words):
                i += 2
            else:
                i += 1
        if i >= len(words) or words[i] != "push":
            continue
        args = words[i + 1:]
        flags = [a for a in args if a.startswith("-")]
        plain = [a for a in args if not a.startswith("-")]
        if any(f in ("--all", "--mirror") for f in flags):
            ask("This git push sends every branch, including main. The owner decides what reaches main.")
        refspecs = plain[1:]          # plain[0] is the remote
        targets = set()
        for r in refspecs:
            r = r.lstrip("+")
            dst = r.split(":")[-1] if ":" in r else r
            targets.add(dst.replace("refs/heads/", ""))
        if targets & PROTECTED:
            ask("This git push targets the main branch. On many projects that puts a site live. The owner decides what reaches main.")
        if refspecs and "HEAD" not in targets:
            continue                   # an explicit other branch: fine
        branch = current_branch(directory)
        if branch is None:
            ask("This git push has no branch named and the current branch could not be read. Confirm it is not main.")
        if branch in PROTECTED:
            ask(f"This git push would push '{branch}' from {directory}. On many projects that puts a site live. The owner decides what reaches main.")
    sys.exit(0)

main()
