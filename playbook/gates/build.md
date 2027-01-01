# Build gate

> A build is not done until every line is true. A line you could not check is reported as unverified. A line that cannot apply to this job (no motion, no input field, a single static page) is reported as not applicable, with one reason.

- [ ] The work has numbered acceptance criteria, written before the code. Fails if they were written after.
- [ ] Each criterion is shown met, with where it was checked. Fails if any has no proof.
- [ ] There is a test for the logic or wording that changed. It was seen to fail without the change. Fails if the change has none and a test was possible, or if there is one and nothing shows it failing.
- [ ] The tests for the acceptance criteria were committed before the code. Fails unless git history shows that test commit first.
- [ ] Every acceptance criterion has a test. Fails if any has none and a test was possible.
- [ ] Tests of logic that reads data use a hard made-up case (`agents/test-writer.md`). Fails on the tidy sample alone, or on real personal data. Not applicable if the logic reads no data.
- [ ] If the change alters who sees something or what it is called, every test was searched for the old behaviour. Fails if one still expects it. Not applicable if neither changed.
- [ ] `tools/judge-intact.sh` passes: the first commit holds only tests, and no criterion test changed after it. Fails on a finding with no reason in the report agreed by the owner or a reviewer.
- [ ] The report names which exit the loop took: success, budget (three attempts at one check) or stall (the same result twice). Fails if it does not, or if work went on past budget or stall without a change of plan.
- [ ] Every failure in the report reads Expected / Saw / Where to look / Already tried. Fails on a bare "failed" or "does not work".
- [ ] The story's Progress block (goal, tried, known, next, never) matches the state at the end. Fails if a fresh session reading it would repeat a dead end.
- [ ] Type checks and the project's full local check pass. They ran on the branch with the current main brought in. Fails on any new error, if the check was skipped, or if main had moved and was not brought in. An error already on main is listed apart, shown by the same check on main. If part was cancelled, timed out or never started, the line is unverified and the report says how much ran.
- [ ] The same problem was searched for elsewhere, fixed there too, and listed.
- [ ] Each figure or date shown in more than one place comes from one source. Fails if two places work it out separately or disagree. Hand-typed copy on a static page only has to match. Not applicable if none is shown twice.
- [ ] A change to how a page looks or reads left its logic alone: the same inputs gave the same results in the old and new versions. Fails if a result differs or the two were not compared. Not applicable if the story is a logic change, the page is new or it has no logic.
- [ ] A claim that something predicts or improves an outcome had its plan frozen first, and the report gives the base rate and, for a prediction, the false alarms. Fails if either is missing or the plan changed after the results were seen. Not applicable if no such claim is made; a speed fix is proved by its own measurement.
- [ ] Checked on the real surface: the phone, the browser, the published site.
  Fails if only unit tests were run.
- [ ] Where sign-in, onboarding or links into the app are touched: the signed-out journey was run in a private window.
- [ ] If the build changed what a person sees: it was shot at 375x667, 390x844 and 1440 px, text contrast was measured against WCAG 2.1 AA, and where there was a mockup the built screen matches it at the same sizes. Fails if the screen changed and any of these was skipped.
- [ ] Every screen touched has loading, empty, full, error and slow-network states. Fails if any is missing, or if a failed read shows as zero, empty or all clear.
- [ ] Data rules are checked as signed out, as a member and as another member, where data is touched.
- [ ] No secret is in the client or in the diff. Fails on any key, token or password.
- [ ] No check, test or security rule was switched off to make it pass.
- [ ] Nothing that cannot be undone (pushing main, merging, a production deploy, a migration, deleting branches or data, sending, spending, an app store submission) happened without the owner's yes for that action. Cleanup-level actions had a reviewer. See "Gates priced by undo" in `roles/build.md`.
- [ ] After release, each criterion was checked on the live product and what real users ran into was written in `studio/STATUS.md` or the report. Fails if the report says "live" and nobody saw it live. Not applicable, with one reason, if nothing shipped.
- [ ] The report lists what is unverified and gives the owner's steps as commands.
- [ ] A reviewer that has not seen the work checked it against this gate; its blockers are fixed or listed as unverified.
