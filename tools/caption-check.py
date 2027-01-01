#!/usr/bin/env python3
"""Check caption files (.srt or .vtt) against the rules in playbook/video/captions.md.

Usage: python3 caption-check.py [--chars 42] [--cps 17] [--fps 30] FILE [FILE ...]

Flags, by caption number: more than 2 lines, a line over --chars characters, reading speed over
--cps characters a second, on screen under 0.83 s or over 7 s, overlapping the next caption,
a gap under 2 frames, an empty caption, captions out of order, and em dashes.
Prints FILE:N: KIND: text, then a count. Exit code 1 if anything was flagged.
Each flag is fixed, or kept with a one-line written reason. It cannot tell if the words match
the audio: listen and read along for that.
"""
import argparse
import re
import sys

TIME = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})[,.](\d{3})")
ARROW = re.compile(r"^\s*(\S+)\s+-->\s+(\S+)")
TAGS = re.compile(r"<[^>]+>|\{\\[^}]*\}")
EM_DASH = "\u2014"


def secs(stamp):
    m = TIME.fullmatch(stamp.strip())
    if not m:
        return None
    h, mi, s, ms = m.groups()
    return int(h or 0) * 3600 + int(mi) * 60 + int(s) + int(ms) / 1000.0


def cues(path):
    text = open(path, encoding="utf-8-sig", errors="replace").read().replace("\r\n", "\n")
    out, n = [], 0
    for block in re.split(r"\n\s*\n", text):
        lines = [l for l in block.split("\n") if l.strip() != ""]
        idx = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if idx is None:
            continue
        m = ARROW.match(lines[idx])
        if not m:
            continue
        n += 1
        start, end = secs(m.group(1)), secs(m.group(2))
        body = [TAGS.sub("", l).strip() for l in lines[idx + 1:]]
        out.append((n, start, end, body))
    return out


def check(path, max_chars, max_cps, fps):
    flags = 0

    def flag(n, kind, msg):
        nonlocal flags
        flags += 1
        print(f"{path}:{n}: {kind}: {msg}")

    items = cues(path)
    if not items:
        flag(0, "empty", "no captions found")
        return flags
    gap_min = 2.0 / fps
    for i, (n, start, end, body) in enumerate(items):
        if start is None or end is None:
            flag(n, "time", "could not read the timecodes")
            continue
        dur = end - start
        text = " ".join(body)
        if not text:
            flag(n, "empty", "caption has no words")
        if len(body) > 2:
            flag(n, "lines", f"{len(body)} lines, at most 2")
        for line in body:
            if len(line) > max_chars:
                flag(n, "length", f"{len(line)} characters, at most {max_chars}: {line}")
        if EM_DASH in text:
            flag(n, "em dash", text)
        if dur <= 0:
            flag(n, "time", f"ends before it starts ({start:.3f} to {end:.3f} s)")
            continue
        if dur < 0.83:
            flag(n, "short", f"on screen {dur:.2f} s, at least 0.83 s")
        if dur > 7.0:
            flag(n, "long", f"on screen {dur:.2f} s, split it under 7 s")
        cps = len(text) / dur
        if cps > max_cps:
            flag(n, "speed", f"{cps:.1f} characters a second, at most {max_cps}: {text}")
        if i + 1 < len(items):
            nxt = items[i + 1][1]
            if nxt is not None:
                if nxt < start:
                    flag(n, "order", "the next caption starts before this one")
                elif nxt < end:
                    flag(n, "overlap", f"runs {end - nxt:.3f} s into the next caption")
                elif 0 < nxt - end < gap_min:
                    flag(n, "gap", f"gap of {nxt - end:.3f} s to the next caption, leave 0 or at least {gap_min:.3f} s")
    print(f"{path}: {len(items)} captions checked.")
    return flags


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+")
    p.add_argument("--chars", type=int, default=42)
    p.add_argument("--cps", type=float, default=17.0)
    p.add_argument("--fps", type=float, default=30.0)
    args = p.parse_args()
    flags = 0
    for f in args.files:
        try:
            flags += check(f, args.chars, args.cps, args.fps)
        except OSError as e:
            print(f"{f}:0: unreadable: {e}")
            flags += 1
    print(f"{flags} flag{'s' if flags != 1 else ''}.")
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
