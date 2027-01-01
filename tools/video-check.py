#!/usr/bin/env python3
"""Measure a rendered video against a delivery target, with numbers.

Usage:
  python3 video-check.py --probe FILE [FILE ...]
  python3 video-check.py --target vertical [--holds 0-2.5,14-16] [--sheet sheet.png] FILE [FILE ...]

--probe     Print what each file is (size, rate, codecs, colour, audio, length). For the footage log.
--target    vertical | landscape | square | portrait | broadcast | none. Checks the spec in
            playbook/video/delivery.md section 1, then runs the motion and sound measures.
--holds     Planned holds and freezes from the paper edit, as start-end seconds. A freeze or black
            stretch inside one of these is reported as planned; any other is a flag.
--lufs, --tp  Override the loudness target and true-peak ceiling (an owner's written spec).
--sheet     Also write a contact sheet (up to 64 frames, 8 across) to this PNG. Look at all of it.

Needs ffmpeg and ffprobe. Prints one line per check as PASS, FLAG or INFO, then a count.
Exit code 1 if anything was flagged, 3 if ffmpeg is missing. Measure the final encoded file,
never the timeline. A clean report is a floor, not taste: still watch it, with sound and muted.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys

TARGETS = {
    "vertical": {"sizes": [(1080, 1920)], "lufs": -14.0, "tp": -2.0},
    "landscape": {"sizes": [(1920, 1080), (3840, 2160)], "lufs": -14.0, "tp": -2.0},
    "square": {"sizes": [(1080, 1080)], "lufs": -14.0, "tp": -2.0},
    "portrait": {"sizes": [(1080, 1350)], "lufs": -14.0, "tp": -2.0},
    "broadcast": {"sizes": None, "lufs": -23.0, "tp": -1.0, "lufs_tol": 0.5},
    "none": {"sizes": None, "lufs": None, "tp": None},
}
FPS_OK = [23.976, 24, 25, 29.97, 30, 50, 59.94, 60]
MIN_KBPS = {1080: 8000, 2160: 35000}  # at 24 to 30 fps; high frame rates get 1.5x
CHANGE = 0.03  # scene score that counts as a picture change: a cut, or a stop-motion step
HARD = 0.2     # a hard cut; flash frames are looked for only between hard cuts


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", "-i", path])
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)


def rate(s):
    try:
        n, d = s.split("/")
        return round(float(n) / float(d), 3) if float(d) else 0.0
    except (ValueError, AttributeError):
        return 0.0


def streams(info, kind):
    return [s for s in info.get("streams", []) if s.get("codec_type") == kind]


def describe(path, info):
    v = (streams(info, "video") or [{}])[0]
    a = (streams(info, "audio") or [None])[0]
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    kbps = int(info.get("format", {}).get("bit_rate", 0) or 0) // 1000
    fps = rate(v.get("avg_frame_rate", "0/1"))
    colour = "/".join(v.get(k, "unset") for k in ("color_primaries", "color_transfer", "color_space"))
    line = (f"{path}: {dur:.2f} s, {v.get('width')}x{v.get('height')}, {fps} fps, {v.get('codec_name')} "
            f"{v.get('profile', '')}, {v.get('pix_fmt')}, colour {colour}, range {v.get('color_range', 'unset')}, "
            f"{kbps} kbps")
    if a:
        line += f"; audio {a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch"
    else:
        line += "; no audio"
    return line, v, a, dur, fps, kbps


def parse_holds(text):
    holds = []
    for part in (text or "").split(","):
        if "-" in part:
            a, b = part.split("-", 1)
            holds.append((float(a), float(b)))
    return holds


def inside(start, end, holds, slack=0.1):
    return any(start >= h0 - slack and end <= h1 + slack for h0, h1 in holds)


def measure(path, dur):
    """One pass: freezes, black, cut times and loudness."""
    vf = ("freezedetect=n=-60dB:d=0.5,blackdetect=d=0.1:pix_th=0.10,"
          f"select='gt(scene,{CHANGE})',metadata=print:key=lavfi.scene_score")
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", vf,
             "-af", "ebur128=peak=true", "-f", "null", "-"])
    err = r.stderr
    freezes, starts = [], re.findall(r"freeze_start: ([\d.]+)", err)
    ends = re.findall(r"freeze_end: ([\d.]+)", err)
    for i, s in enumerate(starts):
        freezes.append((float(s), float(ends[i]) if i < len(ends) else dur))
    blacks = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)]
    cuts = [(float(t), float(sc)) for t, sc in
            re.findall(r"pts_time:([\d.]+)\s*\n.*?lavfi\.scene_score=([\d.]+)", err)]
    summary = err.split("Summary:")[-1] if "Summary:" in err else ""
    m_i = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", summary)
    m_tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
    lufs = float(m_i.group(1)) if m_i and m_i.group(1) != "-inf" else None
    tp = float(m_tp.group(1)) if m_tp and m_tp.group(1) != "-inf" else None
    return freezes, blacks, cuts, lufs, tp


def sheet(path, dur, out):
    step = max(0.25, dur / 64.0)
    tiles = min(64, max(1, int(dur / step) + 1))
    rows = (tiles + 7) // 8
    vf = f"fps=1/{step:.4f},scale=270:-2,tile=8x{rows}:padding=4:margin=4"
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", path, "-vf", vf,
             "-frames:v", "1", out])
    return r.returncode == 0, step


def check(path, target, holds, lufs_t, tp_t, sheet_out):
    flags = 0

    def say(kind, msg):
        nonlocal flags
        if kind == "FLAG":
            flags += 1
        print(f"{path}: {kind}: {msg}")

    info = probe(path)
    if not info:
        say("FLAG", "ffprobe could not read the file")
        return flags
    line, v, a, dur, fps, kbps = describe(path, info)
    print(line)
    spec = TARGETS[target]
    w, h = v.get("width"), v.get("height")

    if spec["sizes"] is not None:
        ok = (w, h) in spec["sizes"]
        say("PASS" if ok else "FLAG", f"size {w}x{h}, target {' or '.join(f'{x}x{y}' for x, y in spec['sizes'])}")
    if target != "none":
        say("PASS" if any(abs(fps - f) < 0.01 for f in FPS_OK) else "FLAG", f"frame rate {fps} fps")
        if target != "broadcast":
            say("PASS" if v.get("codec_name") == "h264" else "FLAG", f"video codec {v.get('codec_name')}, want h264")
            say("PASS" if v.get("pix_fmt") == "yuv420p" else "FLAG", f"pixel format {v.get('pix_fmt')}, want yuv420p")
            tags = [v.get(k) for k in ("color_primaries", "color_transfer", "color_space")]
            say("PASS" if all(t == "bt709" for t in tags) else "FLAG",
                f"colour tags {'/'.join(str(t) for t in tags)}, want bt709 on all three")
            short = min(w or 0, h or 0)
            need = MIN_KBPS[2160] if short >= 2160 else MIN_KBPS[1080] if short >= 1080 else 0
            if fps > 31:
                need = int(need * 1.5)
            if need:
                say("PASS" if kbps >= need else "FLAG", f"bitrate {kbps} kbps, want at least {need}")
        if a is None:
            say("FLAG", "no audio stream (add a silent track only if the brief says the film is silent)")
        else:
            say("PASS" if str(a.get("sample_rate")) == "48000" else "FLAG", f"audio {a.get('sample_rate')} Hz, want 48000")
            if target != "broadcast":
                say("PASS" if a.get("codec_name") == "aac" else "FLAG", f"audio codec {a.get('codec_name')}, want aac")
                say("PASS" if a.get("channels") == 2 else "FLAG", f"audio {a.get('channels')} channels, want 2 (stereo)")

    freezes, blacks, cuts, lufs, tp = measure(path, dur)
    for s, e in freezes:
        planned = inside(s, e, holds)
        say("INFO" if planned else "FLAG", f"freeze {s:.2f} to {e:.2f} s ({e - s:.2f} s){' planned' if planned else ' not in --holds'}")
    for s, e in blacks:
        planned = inside(s, e, holds)
        say("INFO" if planned else "FLAG", f"black {s:.2f} to {e:.2f} s{' planned' if planned else ' not in --holds'}")
    if not freezes:
        say("PASS", "no freezes over 0.5 s")
    if not blacks:
        say("PASS", "no black frames")
    hard = [t for t, sc in cuts if sc >= HARD]
    if fps:
        for i in range(len(hard) - 1):
            if (hard[i + 1] - hard[i]) * fps < 3:
                say("FLAG", f"possible flash frame: hard cuts at {hard[i]:.3f} and {hard[i + 1]:.3f} s are under 3 frames apart")
    times = ", ".join(f"{t:.2f}" for t, _ in cuts[:40])
    say("INFO", f"{len(cuts)} picture changes ({len(hard)} hard cuts) at: {times}{' ...' if len(cuts) > 40 else ''}")

    lt = lufs_t if lufs_t is not None else spec["lufs"]
    tt = tp_t if tp_t is not None else spec["tp"]
    tol = spec.get("lufs_tol", 1.0)
    if a is not None:
        if lufs is None:
            say("FLAG", "loudness could not be measured")
        elif lt is not None:
            say("PASS" if abs(lufs - lt) <= tol else "FLAG", f"integrated loudness {lufs:.1f} LUFS, target {lt:.1f} +/- {tol}")
        else:
            say("INFO", f"integrated loudness {lufs:.1f} LUFS")
        if tp is not None and tt is not None:
            say("PASS" if tp <= tt else "FLAG", f"true peak {tp:.1f} dBTP, ceiling {tt:.1f}")
        elif tp is not None:
            say("INFO", f"true peak {tp:.1f} dBTP")

    if sheet_out:
        ok, step = sheet(path, dur, sheet_out)
        say("INFO" if ok else "FLAG", f"contact sheet {'written to ' + sheet_out if ok else 'failed'}, one frame every {step:.2f} s")
    return flags


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+")
    p.add_argument("--probe", action="store_true")
    p.add_argument("--target", choices=sorted(TARGETS), default="none")
    p.add_argument("--holds", default="")
    p.add_argument("--lufs", type=float)
    p.add_argument("--tp", type=float)
    p.add_argument("--sheet")
    args = p.parse_args()

    if not shutil.which("ffprobe") or not shutil.which("ffmpeg"):
        print("ffmpeg and ffprobe are needed. Without them, mark the measured video lines of the gate unverified.")
        return 3
    if args.sheet and len(args.files) > 1:
        print("--sheet takes one file at a time.")
        return 2

    if args.probe:
        bad = 0
        for f in args.files:
            info = probe(f)
            if not info:
                print(f"{f}: FLAG: ffprobe could not read the file")
                bad += 1
                continue
            print(describe(f, info)[0])
        return 1 if bad else 0

    holds = parse_holds(args.holds)
    flags = sum(check(f, args.target, holds, args.lufs, args.tp, args.sheet) for f in args.files)
    print(f"{flags} flag{'s' if flags != 1 else ''}.")
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
