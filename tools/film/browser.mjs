// Finds Playwright from the film's own folder and opens a browser: CHROME, then installed Chrome, then Playwright's Chromium.
import { createRequire } from "node:module";
import { join } from "node:path";

export async function launch(folder) {
  let chromium;
  try { ({ chromium } = createRequire(join(folder, "x.js"))("playwright")); }
  catch { throw new Error(`Playwright is not installed. Run: cd "${folder}" && npm install playwright`); }
  if (process.env.CHROME) return chromium.launch({ executablePath: process.env.CHROME });
  try { return await chromium.launch({ channel: "chrome" }); }
  catch {
    try { return await chromium.launch(); }
    catch { throw new Error("No browser found. Install Chrome, or run: npx playwright install chromium"); }
  }
}
