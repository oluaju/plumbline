#!/usr/bin/env python3
"""
Film gate: measures a rendered product video and fails it by number.

  python3 gate.py FILM.mp4 --format 16:9 --length 30 --map SOUND.md --treatment TREATMENT.md
  python3 gate.py FILM.mp4 ... --muted          # the same file with its sound removed

Exit 0 only when every check passes. Prints a report (and writes it with --report).

Checks (sound on):
  format    size, frame rate and length match the format
  opening   the film doesn't open on black
  loudness  integrated -14 LUFS +/-1, true peak at or under -2 dBTP
  cuts      every picture cut is within 2 frames of a sound event in the map,
            and every mapped cut sound is actually there in the audio (an onset)
  reveal    the reveal is among the 3 loudest moments, and the 0.4 s before it
            is at least 6 dB under the reveal
  words     every shot has at most 4 words on screen, and the words are on the frame (OCR)
--muted runs format, opening, cuts (picture side) and words on a copy with no audio:
the words alone have to carry the film.

Needs: ffmpeg/ffprobe, Python 3 with numpy. tesseract is optional (OCR); without it the word
check falls back to the counts in TREATMENT.md and says so.
"""
import argparse, json, math, os, re, shutil, subprocess, sys, tempfile

FORMATS = {"16:9": (1920, 1080), "9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080)}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def json_block(path):
    """The first ```json block in a markdown file."""
    if not path or not os.path.exists(path):
        return None
    m = re.search(r"```json\s*(\{.*?\})\s*```", open(path, encoding="utf-8").read(), re.S)
    return json.loads(m.group(1)) if m else None


def probe(f):
    r = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate",
             "-show_entries", "format=duration", "-of", "json", f])
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = any(s["codec_type"] == "audio" for s in d["streams"])
    n, dd = (v["r_frame_rate"].split("/") + ["1"])[:2]
    return {"w": v["width"], "h": v["height"], "fps": float(n) / float(dd), "dur": float(d["format"]["duration"]), "audio": a}


def scene_cuts(f, thresh):
    r = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", f"select='gt(scene,{thresh})',showinfo", "-an", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    out = []
    for t in ts:
        if not out or t - out[-1] > 0.15:
            out.append(t)
    return out


def ebur128(f):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-v", "verbose", "-i", f, "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"])
    series = [(float(t), float(m)) for t, m in re.findall(r"t:\s*([0-9.]+).*?M:\s*(-?[0-9.]+|-inf)", r.stderr) if m != "-inf"]
    summ = r.stderr[r.stderr.rfind("Summary:"):]
    I = re.search(r"I:\s*(-?[0-9.]+|-inf) LUFS", summ)
    TP = re.search(r"Peak:\s*(-?[0-9.]+|-inf) dBFS", summ)
    return series, (float(I.group(1)) if I else None), (float(TP.group(1)) if TP else None)


def pcm(f, sr=48000):
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32), sr


def rms_db(x):
    import numpy as np
    if len(x) == 0:
        return -120.0
    v = float(np.sqrt(np.mean(np.square(x.astype(np.float64)))))
    return 20 * math.log10(v) if v > 1e-6 else -120.0


def onset_db(x, sr, t):
    """How far the level rises at t: the loudest 20 ms in [t-30 ms, t+80 ms] over the median 20 ms in [t-400 ms, t-60 ms]."""
    import numpy as np
    w = int(0.02 * sr)
    def frames(a, b):
        a, b = max(0, int(a * sr)), max(0, int(b * sr))
        seg = x[a:b]
        n = len(seg) // w
        if n == 0:
            return np.array([-120.0])
        s = seg[: n * w].reshape(n, w).astype(np.float64)
        v = np.sqrt(np.mean(s * s, axis=1))
        return 20 * np.log10(np.maximum(v, 1e-6))
    return float(np.max(frames(t - 0.03, t + 0.08)) - np.median(frames(t - 0.4, t - 0.06)))


def luma(f, t):
    r = run(["ffmpeg", "-hide_banner", "-ss", f"{t:.3f}", "-i", f, "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"])
    m = re.search(r"YAVG=([0-9.]+)", r.stderr)
    return float(m.group(1)) if m else None


def ocr_words(f, t, tmpdir, w):
    if not shutil.which("tesseract"):
        return None
    png = os.path.join(tmpdir, f"ocr-{t:.2f}.png")
    # light text on dark and dark on light both read better after a greyscale, contrast-stretched upscale
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f, "-frames:v", "1", "-vf", f"scale={w * 2}:-1,format=gray", png])
    txt = run(["tesseract", png, "-", "--psm", "11"]).stdout
    inv = os.path.join(tmpdir, f"ocr-{t:.2f}-inv.png")
    run(["ffmpeg", "-v", "error", "-y", "-i", png, "-vf", "negate", inv])
    txt += "\n" + run(["tesseract", inv, "-", "--psm", "11"]).stdout
    return txt.lower()


def tokens(s):
    return [t for t in re.findall(r"[a-z0-9']+", s.lower().replace("’", "'")) if t]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--format", required=True, choices=list(FORMATS))
    ap.add_argument("--length", type=float, required=True, help="target length in seconds")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--map", help="SOUND.md (its ```json block: events, reveal)")
    ap.add_argument("--treatment", help="TREATMENT.md (its ```json block: shots with t0, t1, words)")
    ap.add_argument("--muted", action="store_true", help="check the film with its sound removed")
    ap.add_argument("--scene", type=float, default=0.04, help="scene-change threshold for picture cuts. Hard cuts between two dark shots score 0.07-0.1, slow pushes and fades under 0.025; the treatment check catches any extra or missed cut")
    ap.add_argument("--report", help="write the report here (markdown); a sheet of each shot's settled frame goes beside it")
    ap.add_argument("--seen-by-eye", default="", help="shot numbers a person has looked at and read the words on (comma-separated), "
                    "for type OCR can't read (dark words on a glowing button, say). The report names them.")
    a = ap.parse_args()

    lines, fails = [], []
    def check(name, ok, detail):
        lines.append(f"- **{name}: {'PASS' if ok else 'FAIL'}.** {detail}")
        if not ok:
            fails.append(name)

    tmp = tempfile.mkdtemp(prefix="pf-gate-")
    film = a.film
    if a.muted:
        film = os.path.join(tmp, "muted.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-i", a.film, "-an", "-c:v", "copy", film])

    smap, treat = json_block(a.map), json_block(a.treatment)
    p = probe(film)
    frame = 1.0 / a.fps
    W, H = FORMATS[a.format]

    # format
    ok = p["w"] == W and p["h"] == H and abs(p["fps"] - a.fps) < 0.01 and abs(p["dur"] - a.length) <= frame + 0.001
    check("Format", ok, f"{p['w']}×{p['h']} at {p['fps']:.3f} fps, {p['dur']:.3f} s; needs {W}×{H} at {a.fps:g} fps, {a.length:.3f} s ±1 frame.")
    if a.muted:
        check("Sound removed", not p["audio"], "The checked copy has no audio stream." if not p["audio"] else "The copy still has audio.")

    # opening
    y0, y1 = luma(film, 0.05), luma(film, 0.5)
    ok = y0 is not None and (y0 > 20 or (y1 is not None and y1 > 20 and abs(y1 - y0) > 4))
    check("Opening", ok, f"Mean brightness {y0:.0f} at 0.05 s and {y1:.0f} at 0.5 s (0–255). A film opens on a picture, not a fade up from black on a still frame.")

    # picture cuts
    cuts = [c for c in scene_cuts(film, a.scene) if 0.2 < c < p["dur"] - 0.1]
    planned = [s["t0"] for s in (treat or {}).get("shots", [])[1:]]
    events = (smap or {}).get("events", [])
    evt_times = [e["t"] for e in events]
    if not smap:
        check("Sound map", False, "No SOUND.md map (```json block with events and reveal): nothing can be checked against the plan.")
    far = []
    for c in cuts:
        near = min((abs(c - t) for t in evt_times), default=99)
        if near > 2 * frame + 1e-6:
            far.append(f"{c:.2f} s ({near * 1000:.0f} ms from the nearest sound)" if near < 99 else f"{c:.2f} s")
    check("Cuts on sound", bool(smap) and bool(cuts) and not far,
          f"{len(cuts)} picture cuts found at {', '.join(f'{c:.2f}' for c in cuts) or 'none'} s. "
          + (f"Off the sound by more than 2 frames: {'; '.join(far)}." if far else ("Each is within 2 frames of a sound event in the map." if cuts else "No hard cuts at all: the shots dissolve, so nothing lands on a sound.")))
    if planned:
        missed = [t for t in planned if min((abs(t - c) for c in cuts), default=99) > 2 * frame + 1e-6]
        extra = [c for c in cuts if min((abs(t - c) for t in planned), default=99) > 2 * frame + 1e-6]
        check("Cuts as planned", not missed and not extra,
              f"Treatment cuts at {', '.join(f'{t:g}' for t in planned)} s. "
              + (f"Not seen in the picture: {', '.join(f'{t:g}' for t in missed)}. " if missed else "")
              + (f"Not in the treatment: {', '.join(f'{c:.2f}' for c in extra)}." if extra else "")
              + ("All found, none extra." if not missed and not extra else ""))

    # sound
    if not a.muted:
        series, I, TP = ebur128(film)
        okL = I is not None and TP is not None and -15.0 <= I <= -13.0 and TP <= -2.0
        check("Loudness", okL, f"Integrated {I} LUFS, true peak {TP} dBTP; needs −14 ±1 LUFS and at most −2 dBTP.")
        x, sr = pcm(film)
        if smap:
            deaf = []
            for e in events:
                if e.get("kind") in ("cut", "tap", "reveal") and e.get("sound", "none") not in ("none", "silence"):
                    d = onset_db(x, sr, e["t"])
                    if d < float(smap.get("onset_db", 2.0)):
                        deaf.append(f"{e['t']:g} s {e.get('sound')} (+{d:.1f} dB)")
            check("Map is real", not deaf, "Every mapped cut, tap and reveal sound rises out of the mix where the map says."
                  if not deaf else f"Not heard where the map puts them: {'; '.join(deaf)}.")
            rv = smap.get("reveal")
            if rv is None:
                check("Reveal", False, "The map names no reveal time.")
            else:
                # the 3 loudest moments: momentary-loudness peaks at least 1 s apart
                peaks = sorted(series, key=lambda s: -s[1])
                top = []
                for t, m in peaks:
                    if all(abs(t - u) >= 1.0 for u, _ in top):
                        top.append((t, m))
                    if len(top) == 3:
                        break
                # momentary loudness looks back 0.4 s, so a hit at rv shows from rv to rv + 0.5
                hit = any(rv - 0.05 <= t <= rv + 0.6 for t, _ in top)
                check("Reveal is loud", hit, f"Reveal at {rv:g} s. The 3 loudest moments (momentary LUFS): "
                      + ", ".join(f"{t:.1f} s ({m:.1f})" for t, m in top) + ".")
                pre = rms_db(x[int((rv - 0.4) * sr): int(rv * sr)])
                post = rms_db(x[int(rv * sr): int((rv + 0.4) * sr)])
                check("Breath before reveal", post - pre >= 6.0, f"The 0.4 s before the reveal sits at {pre:.1f} dB and the reveal at {post:.1f} dB RMS: {post - pre:.1f} dB under (needs ≥ 6).")

    # words on screen
    shots = (treat or {}).get("shots", [])
    if not shots:
        check("Words", False, "No TREATMENT.md shot list (```json block with shots: t0, t1, words).")
    else:
        rows, over, unseen = [], [], []
        eye = {x.strip() for x in a.seen_by_eye.split(",") if x.strip()}
        ocr = shutil.which("tesseract") is not None
        for s in shots:
            words = s.get("words", "")
            n = len(tokens(words))
            if n > 4:
                over.append(f"shot {s.get('n')}: {n}")
            seen = "n/a"
            if ocr and words:
                txt = ocr_words(film, min(s["t1"] - 0.35, p["dur"] - 0.1), tmp, W)
                tk = tokens(words)
                flat = re.sub(r"\s+", "", txt)  # display type often reads as "morn ing": match with the spaces closed too
                got = [t for t in tk if t in txt or t in flat]
                seen = f"{len(got)}/{len(tk)}"
                if len(got) < math.ceil(len(tk) * 0.6):
                    if str(s.get("n")) in eye:
                        seen += ", read by eye"
                    else:
                        unseen.append(f"shot {s.get('n')} ({seen})")
            rows.append(f"| {s.get('n')} | {s['t0']:g}–{s['t1']:g} | {words or '(no words)'} | {n} | {seen} |")
        lines.append("\n**Each shot's words** (the film has to carry its message on these alone):\n\n| Shot | Time (s) | Words on screen | Count | Read off the frame |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
        if a.report:
            # one settled frame per shot, side by side: the words-only film at a glance
            sheet = os.path.splitext(a.report)[0] + "-shots.jpg"
            ins = []
            for s in shots:
                ins += ["-ss", f"{min(s['t1'] - 0.35, p['dur'] - 0.1):.3f}", "-i", film]
            cols = 5
            fc = "".join(f"[{i}:v]scale=480:-1,setsar=1[v{i}];" for i in range(len(shots)))
            pos = []
            for i in range(len(shots)):
                x = "+".join(["w0"] * (i % cols)) or "0"
                y = "+".join(["h0"] * (i // cols)) or "0"
                pos.append(f"{x}_{y}")
            fc += "".join(f"[v{i}]" for i in range(len(shots))) + f"xstack=inputs={len(shots)}:layout={'|'.join(pos)}:fill=gray[o]"
            run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-frames:v", "1", "-q:v", "3", sheet])
            if os.path.exists(sheet):
                lines.append(f"- Each shot's settled frame: `{os.path.basename(sheet)}`.")
        check("At most 4 words a shot", not over, "Every shot has 4 words or fewer." if not over else f"Too many words: {', '.join(over)}.")
        if ocr:
            check("Words are on screen", not unseen, "Each shot's words were read off its settled frame (by OCR, or by eye where the report says so)."
                  if not unseen else f"OCR couldn't find the words of {', '.join(unseen)}. Look at those frames.")
        else:
            lines.append("- Words on screen: not read off the frames (tesseract isn't installed); counted from TREATMENT.md only.")

    head = f"# Gate: {os.path.basename(a.film)} ({a.format}{', sound removed' if a.muted else ''})\n\n**{'PASS' if not fails else 'FAIL'}**" + (f": {', '.join(fails)}" if fails else "") + "\n"
    out = head + "\n" + "\n".join(lines) + "\n"
    print(out)
    if a.report:
        with open(a.report, "w", encoding="utf-8") as fh:
            fh.write(out)
    shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
