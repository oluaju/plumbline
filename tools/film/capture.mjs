#!/usr/bin/env node
// Takes a phone-size picture of a real page and notes where its buttons are.
//   node capture.mjs FILM_FOLDER URL NAME [selector ...]
// Writes FILM_FOLDER/captures/NAME.png (402 x 874 points, 3x) and NAME.json (each selector's box, in points).
// URL may be a file path. It opens the page signed out and clicks nothing.
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { launch } from "./browser.mjs";

const [dir, url, name, ...selectors] = process.argv.slice(2);
if (!dir || !url || !/^[\w-]+$/.test(name ?? "")) { console.error("usage: capture.mjs FILM_FOLDER URL NAME [selector ...]"); process.exit(2); }
let browser;
try {
  browser = await launch(resolve(dir));
  const page = await browser.newPage({ viewport: { width: 402, height: 874 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  const res = await page.goto(existsSync(url) ? pathToFileURL(resolve(url)).href : url, { waitUntil: "load" });
  if (res && !res.ok() && res.status() !== 0) throw new Error(`the page answered ${res.status()}`);
  await page.evaluate(() => document.fonts.ready);
  const boxes = {};
  for (const s of selectors) {
    boxes[s] = await page.locator(s).first().boundingBox({ timeout: 5000 });
    if (!boxes[s]) throw new Error(`${s} is not visible`);
  }
  const out = join(resolve(dir), "captures");
  mkdirSync(out, { recursive: true });
  await page.screenshot({ path: join(out, name + ".png") });
  writeFileSync(join(out, name + ".json"), JSON.stringify(boxes, null, 2) + "\n");
  console.log(join(out, name + ".png"));
} catch (e) {
  console.error("capture.mjs:", e.message);
  process.exitCode = 1;
} finally { await browser?.close(); }
