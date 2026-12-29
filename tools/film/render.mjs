#!/usr/bin/env node
// Turns a film page into video, one picture per frame. Sound is added later by master.py.
//   node render.mjs FILM_FOLDER out.mp4                  the whole film
//   node render.mjs FILM_FOLDER --stills DIR 0 3.5 8     single frames, at these seconds
// FILM_FOLDER holds film.html, which sets window.__film = { width, height, fps, frames },
// window.__ready (a promise) and window.__seekFrame(n). Output paths are read from where you run this.
// Needs: ffmpeg, and Playwright installed in FILM_FOLDER (or a folder above it). CHROME=/path picks a browser.
import { spawn, spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import http from "node:http";
import { cpus, tmpdir } from "node:os";
import { extname, join, resolve, sep } from "node:path";
import { launch } from "./browser.mjs";

const [dir, ...args] = process.argv.slice(2);
if (!dir || !args.length) { console.error("usage: render.mjs FILM_FOLDER out.mp4 | FILM_FOLDER --stills DIR t t ..."); process.exit(2); }
const root = resolve(dir);
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".otf": "font/otf" };
const missing = new Set();

// A server for this folder only, on this machine only.
const server = http.createServer((req, res) => {
  const path = decodeURIComponent(req.url.split("?")[0]);
  try {
    const file = resolve(join(root, path));
    if (!file.startsWith(root + sep)) throw new Error("outside the film folder");
    res.setHeader("content-type", TYPES[extname(file).toLowerCase()] ?? "application/octet-stream");
    res.end(readFileSync(file));
  } catch {
    if (path !== "/favicon.ico") missing.add(path);
    res.statusCode = 404; res.end();
  }
});
await new Promise((ok) => server.listen(0, "127.0.0.1", ok));

let browser, tmp;
try {
  browser = await launch(root);
  const open = async () => {
    const page = await browser.newPage();
    page.on("pageerror", (e) => { console.error("error in film.html:", e.message); });
    await page.goto(`http://127.0.0.1:${server.address().port}/film.html`);
    const film = await page.evaluate(async () => { await window.__ready; return typeof window.__seekFrame === "function" ? window.__film : null; }).catch((e) => { if (!missing.size) throw e; });
    if (missing.size) throw new Error("film.html asks for files that are not there: " + [...missing].join(", "));
    if (!film || !["width", "height", "fps", "frames"].every((k) => Number.isInteger(film[k]) && film[k] > 0)) throw new Error("film.html must set window.__film (width, height, fps, frames) and window.__seekFrame");
    await page.setViewportSize({ width: film.width, height: film.height });
    return { page, film };
  };
  const first = await open();
  const { fps, frames } = first.film;

  if (args[0] === "--stills") {
    const [, out, ...times] = args;
    if (!out || !times.length || times.some((t) => !(Number(t) >= 0))) throw new Error("--stills needs a folder, then times in seconds");
    mkdirSync(out, { recursive: true });
    for (const t of times) {
      await first.page.evaluate((f) => window.__seekFrame(f), Math.min(frames - 1, Math.round(t * fps)));
      await first.page.screenshot({ path: join(out, `${Number(t).toFixed(2).padStart(6, "0")}.png`) });
    }
  } else {
    tmp = mkdtempSync(join(tmpdir(), "film-"));
    const workers = Math.max(1, Math.min(4, Math.floor(cpus().length / 2), frames));
    const color = ["-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"];
    await Promise.all(Array.from({ length: workers }, async (_, w) => {
      const from = Math.floor((frames * w) / workers), to = Math.floor((frames * (w + 1)) / workers);
      const { page } = w ? await open() : first;
      const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", String(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", ...color, join(tmp, `${w}.mp4`)], { stdio: ["pipe", "inherit", "inherit"] });
      const done = new Promise((ok, no) => { ff.on("error", no); ff.on("close", (c) => (c === 0 ? ok() : no(new Error("ffmpeg stopped with code " + c)))); });
      done.catch(() => {}); // reported below, after the pipe closes
      ff.stdin.on("error", () => {});
      for (let f = from; f < to && ff.exitCode === null; f++) {
        await page.evaluate((n) => window.__seekFrame(n), f);
        const jpg = await page.screenshot({ type: "jpeg", quality: 97 });
        if (!ff.stdin.write(jpg)) await Promise.race([new Promise((ok) => ff.stdin.once("drain", ok)), done]);
      }
      ff.stdin.end();
      await done;
    }));
    writeFileSync(join(tmp, "list.txt"), Array.from({ length: workers }, (_, w) => `file '${w}.mp4'`).join("\n"));
    const j = spawnSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(tmp, "list.txt"), "-c", "copy", "-movflags", "+faststart", args[0]], { stdio: "inherit" });
    if (j.status !== 0) throw new Error("ffmpeg could not join the parts");
    console.log(`${args[0]}: ${frames} frames at ${fps} fps`);
  }
} catch (e) {
  console.error("render.mjs:", e.message);
  process.exitCode = 1;
} finally {
  await browser?.close();
  server.close();
  if (tmp) rmSync(tmp, { recursive: true, force: true });
}
