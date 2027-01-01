# Third-party material

## ECC (affaan-m/ECC)
- https://github.com/affaan-m/ECC, read at commit `4adeee6732a12d1540f49a4d50a38ce8c97f9a53`.
- Licence: MIT, Copyright (c) 2026 Affaan Mustafa. Full text: `agents/ECC-LICENSE.txt`.
- Adapted: `agents/typescript-reviewer.md`, `react-reviewer.md`, `swift-reviewer.md`, `database-reviewer.md`, `security-reviewer.md`, `silent-failure-hunter.md`, `seo-specialist.md`. Each has a rules block added at the top (report only, run nothing risky, no secrets, no personal data, the project's rules win) and a new description. The checklists are unchanged. Each file names its source in a comment.
- Rules summarised in our own words in `playbook/roles/launch.md`: adapt the format to the platform, never the voice; specifics beat adjectives; repurpose 3 to 7 claims from one anchor; short video opens on the result; no engagement bait.

## Sources summarised, not copied
Each file names its sources at the end. Nothing below is quoted at length or reproduced.
- `playbook/PRINCIPLES.md`: six design principles from an Instagram carousel by GG Design Hub, in our own words.
- `playbook/MOTION.md`: motion numbers and checks from an X article by Florence (@flxrnc), in our own words.
- `playbook/video/edit.md`, `sound.md`, `picture.md`, `captions.md` and `delivery.md`: editing, sound, colour, caption and delivery practice from Walter Murch's *In the Blink of an Eye*, the Netflix Timed Text Style Guide, W3C WCAG 2.2, EBU R 128, ITU-R BT.709, YouTube Help and other named guides, in our own words. Platform numbers are dated and are re-checked before each delivery.
- `playbook/FRAMEWORKS.md`: eleven marketing frameworks, each credited to its original author and book, summarised from an X post by Kunal Gandhi (@kunalvg).

## Design guides
- `playbook/design/interaction.md`, `consistency.md` and `app-shell.md` summarise public design systems and standards (Material 3, Apple HIG, IBM Carbon, Atlassian, Shopify Polaris, GOV.UK, WCAG 2.2, MDN, web.dev, Nielsen Norman Group, Every Layout, Utopia, Refactoring UI), in our own words, with links at the end of each file. Their topics were suggested by the names of a set of paid skills; those skills were not read or copied.

## Method notes
- `playbook/roles/design.md` takes method from the Juice plugin's public skill text (writing down a screen's system before extending it, carrying a look into other formats, changing only what was asked), in our own words.

## Tools the product film kind uses
None of these are included in this repo. You install them, and each keeps its own licence.
- Playwright: https://github.com/microsoft/playwright (Apache-2.0)
- FFmpeg: https://github.com/FFmpeg/FFmpeg (see its `LICENSE.md`)
- NumPy: https://github.com/numpy/numpy (see its `LICENSE.txt`)
- Tesseract, optional: https://github.com/tesseract-ocr/tesseract (Apache-2.0)
