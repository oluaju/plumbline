#!/usr/bin/env python3
"""
Puts a song under a silent film, shaped and brought to loudness. The picture is not touched.

  python3 master.py SILENT.mp4 SONG OUT.mp4 --map SOUND.md

From the ```json block in SOUND.md:
  "start":     where in the song the film begins, in seconds (default 0)
  "muffle":    [start, end]  the song opens muffled and is fully clear by "end"
  "breath":    [start, end]  silence before the reveal
  "fade_out":  [start, end]  the ending
  "loudness":  {"lufs": -14, "true_peak": -2}

It measures the finished file, and exits 1 if the target was not reached. Needs ffmpeg.
"""
import argparse, json, os, re, subprocess, sys, tempfile


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"{cmd[0]} failed:\n{r.stderr[-2000:]}")
    return r


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


def measure(path):
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    s = e[e.rfind("Summary:"):]
    i, p = re.search(r"I:\s*(-?[\d.]+) LUFS", s), re.search(r"Peak:\s*(-?[\d.]+) dBFS", s)
    if not i or not p or float(i[1]) <= -70:
        sys.exit("The sound is silent, so there is nothing to master.")
    return float(i[1]), float(p[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film")
    ap.add_argument("song")
    ap.add_argument("out")
    ap.add_argument("--map", required=True)
    a = ap.parse_args()
    if os.path.abspath(a.out) in (os.path.abspath(a.film), os.path.abspath(a.song)):
        sys.exit("OUT must be a new file.")
    block = re.search(r"```json\s*(\{.*?\})\s*```", open(a.map, encoding="utf-8").read(), re.S)
    if not block:
        sys.exit(f"{a.map} has no ```json block.")
    m = json.loads(block[1])
    start, length = float(m.get("start", 0)), duration(a.film)
    if duration(a.song) + 0.05 < start + length:
        sys.exit(f"The song is too short: the film needs {length:.1f} s from {start:g} s.")
    want = m.get("loudness", {})
    lufs, peak = float(want.get("lufs", -14)), float(want.get("true_peak", -2))

    graph = [f"[0:a]atrim={start}:{start + length},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[s]"]
    if m.get("muffle"):
        x, y = m["muffle"]
        clear = f"pow(clip((t-{x})/{y - x},0,1),2)"
        graph.append(f"[s]asplit[p][q];[p]lowpass=f=420,volume='1-{clear}':eval=frame[low];[q]volume='{clear}':eval=frame[dry];[low][dry]amix=inputs=2:normalize=0[s2]")
    else:
        graph.append("[s]anull[s2]")
    shape = []
    if m.get("breath"):
        x, y = m["breath"]  # 30 ms down, 10 ms up: a hard edge would click
        shape.append(f"volume='1-clip((t-{x - 0.03})/0.03,0,1)*clip(({y}-t)/0.01,0,1)':eval=frame")
    if m.get("fade_out"):
        x, y = m["fade_out"]
        shape.append(f"afade=t=out:st={x}:d={y - x}:curve=qsin")
    graph.append(f"[s2]{','.join(shape) or 'anull'}[o]")

    with tempfile.TemporaryDirectory(prefix="film-") as tmp:
        dry = os.path.join(tmp, "dry.wav")
        run(["ffmpeg", "-v", "error", "-y", "-i", a.song, "-filter_complex", ";".join(graph), "-map", "[o]", "-c:a", "pcm_f32le", dry])
        gain, ceiling = lufs - measure(dry)[0], peak - 0.5
        for _ in range(10):  # encoding to AAC moves the peak, so every pass is measured on the finished file
            run(["ffmpeg", "-v", "error", "-y", "-i", a.film, "-i", dry, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af",
                 f"volume={gain:.3f}dB,aresample=192000,alimiter=limit={10 ** (ceiling / 20):.5f}:attack=2:release=80:level=disabled:latency=1,aresample=48000",
                 "-c:a", "aac", "-b:a", "320k", "-t", f"{length}", "-map_metadata", "-1", "-movflags", "+faststart", a.out])
            got, tp = measure(a.out)
            ok = abs(got - lufs) <= 0.5 and tp <= peak
            if ok:
                break
            if tp > peak:
                ceiling -= tp - peak + 0.1
            gain += lufs - got
    print(json.dumps({"out": a.out, "lufs": got, "true_peak": tp, "on_target": ok}))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
