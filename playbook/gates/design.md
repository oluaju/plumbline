# Design gate

> A design job is not done until every line is true. A line you could not check is reported as unverified. A line that cannot apply to this job (no motion, no input field, a single static page) is reported as not applicable, with one reason.

- [ ] Shot at 375x667, 390x844 and 1440 px. Fails if anything is clipped, overlapping or cut off at any size.
- [ ] Looked at by eye as well as scanned. Fails if only the scan was run.
- [ ] Every word and picture is real. Fails on placeholder text, a made-up number, name or quote. Sample rows in a mockup pass only when labelled as samples (`RULES.md`).
- [ ] Generated pictures in built work: none, or only what `RULES.md` "Generated pictures and words on screen" allows, with the owner's yes for this job written in the brief (and for paid calls, the number and cost); each one was looked at full size and is listed in the report with its tool, file and where it is used. Fails on a generated person, face, product, product screen, logo or scene shown as real.
- [ ] Every word on screen or on the page is set from a real, licensed font file. Fails on letters drawn by an image or video model.
- [ ] Text contrast is measured. Fails if any text is under the WCAG 2.1 AA ratios (4.5:1, or 3:1 for large text) or was judged by eye.
- [ ] Tap targets are 44 px or more. Fails if any is smaller.
- [ ] The work can be tied to the project's mission in one sentence. Fails if nobody can say how it serves it.
- [ ] Each screen has one hero, and the reading order (first, second, third) was written before the mockup. Fails if a fresh reader takes it in a different order.
- [ ] A reader who has not seen it says what it is and what to do after five seconds. Fails if they cannot, or if a result on the screen leaves them asking what it means or what to do next. [PRINCIPLES 1]
- [ ] Every element has a job that can be named. Fails on decoration with no job. [PRINCIPLES 6]
- [ ] Nothing a person relied on is gone. Fails if the keep, move or drop list is missing or an item has no new place.
- [ ] Every departure from the project's brand is in a conflict table with a recommendation.
  Fails if a colour, font or logo changed without the owner's OK.
- [ ] Spacing is consistent: gaps that should match are equal, matching rows and edges line up, and no logo is cut off, cropped or squeezed. Fails on any uneven gap a fresh reader can point to.
- [ ] Empty, loading, full and error states are designed. Fails if any is missing, or if none, zero, not loaded and could not be read look the same.
- [ ] Figures worked out or fetched from data stay quiet when they are right and speak up when they are not. Fails if an "as of", "partial" or "includes" label stays up while the data is complete and current, if an old, missing or wrong figure does not say so, or if the source is more than one touch away. A limit that is part of the fact, or wording the law or a licence asks for, does not fail. Not applicable if there are no such figures (a price or opening hours the project states itself is not one).
- [ ] Each set of things is shown as rows or as objects by the test in `roles/design.md`. Fails if people must compare like things across separate cards, or if things that differ in kind are forced into one table. Not applicable if the work shows no set of things.
- [ ] Lists of records and data screens were shot at 390 px with the longest rows, and at 100 rows if the list can grow. Fails if a shot that applies is missing. On a data screen it also fails if facts are joined or wrapped instead of in columns, a column was dropped without saying so, or a chart has an unreadable axis or unexplained blank space. Not applicable if there is no list of records, table or chart.
- [ ] The checklists in the design guides that apply were run and reported line by line: the motion audit (`design/interaction.md` section 5) where anything moves, the pre-ship pass (`design/consistency.md` section 5) always, and the prototype review (`design/app-shell.md` section 5) for app screens. Fails on a "no" left with no written reason.
- [ ] Where something moves, its brief gives numbers (damping ratio or curve, duration, stagger) from `MOTION.md`. Fails on "smooth", "bouncy" or a default easing with no number.
- [ ] Nothing moves after loading, and reduced motion has a version. Fails if content shifts when late data arrives, or if a control moves when the data under it changes.
- [ ] Before and after are shown side by side at the same sizes.
- [ ] Where the job has more than one screen, page or slide, the first screen's system (type, colours and their jobs, spacing, shapes, picture treatment, tone) is written in the brief, and every other screen was looked at whole, top to bottom, beside the first. Fails if a screen brings a font, colour, radius, shadow or icon style the system does not have.
- [ ] A change to work that exists touched only what was asked. Fails if anything else moved without a gate failure to justify it.
- [ ] Built screens match the mockup at the same sizes, keyboard open where there is an input. Fails if only the drawing was looked at. Not applicable if nothing was built.
- [ ] The brief names its aim from the project's references, and what this piece takes from each. One reference is enough when that is all there is. If there are none, the report says so and no reference is invented. A reviewer who has not seen the work put it beside the named references and found it holds up and does not look like a template or AI. Fails if the project has references and the aim is empty, if a reference was invented, or if the reviewer found it looks worse and that was neither fixed nor declined with a written reason. The comparison is not applicable when there is no reference to open.
- [ ] The scans in `CHECKS.md` were run (screenshots, contrast, slop scan), and the report says what each found. Any optional skill that ran is named with what it found.
- [ ] A fresh critic scored each line out of 5. Fails if any line is under 4 with no written reason for declining it.
- [ ] A reviewer that has not seen the work checked it against this gate; its blockers are fixed or listed as unverified.
