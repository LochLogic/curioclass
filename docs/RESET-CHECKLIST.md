# Reset checklist

Run this after a long stretch of work, at the end of a push, or before a pool resets: finish what is open, make every
record true, clear what is left over, and start the next stretch from a known point. The lead runs it from the signing
worktree (`S:\CurioClass\_work\claude`), top to bottom. Say "run the reset checklist" to start it.

- **Short reset** (end of a day): parts 1, 2, 3 and 7. **Full reset** (end of a push, or weekly): everything.
- Start and end with `python -X utf8 scripts/reset_check.py`. It gathers most of the facts below in under a minute and
  changes nothing. Add `--trees` on a full reset; that takes about 10 minutes for 400 worktrees, so run it in the
  background.
- Copy the list into the run's own notes and tick it there. This page stays blank.
- A step that cannot be finished gets a row in `data/plans/later.csv`. Nothing is left only in a chat.

## 1. Stop cleanly

- [ ] Start no new work. Let running agents finish, or stop them by their own id.
- [ ] Codex lanes: leave them running, or put a STOP file in each. Write down which, and when their pool refills.
- [ ] Note both pools (percent used, reset time), the running agents and the time.
- [ ] Every worktree used today is saved: work committed, reports filed.

## 2. Finish what is open

- [ ] Merge finished read branches into the lead branch.
- [ ] Fix or park every fault that today's readers reported. Fix safety faults first.
- [ ] Re-sign what the fixes changed. Give a changed question a new blind key read.
- [ ] `scripts/keyread.py count`: no unit reads "fail", and each "incomplete" or "none" has a reason.
- [ ] Record whole-plan reads (`scripts/keyread.py record ... --kind plan`).

## 3. Publish

- [ ] Checks on every course touched: `rows.py check`, `homes.py check`, `plan.py check <course>`,
      `unitplan.py check <course>`, `kit21.py check <course>`, `lesson_course.py <course> <first> <last>`. Every FAIL is
      either gone or also on main today; look, never assume.
- [ ] Private details: search the added lines for names, email addresses, keys, drive paths and em dashes.
- [ ] One combined pull request with everything that is signed. A course chain subject with an unsigned section stays out
      whole.
- [ ] It merged, main's own run passed, and the site and curioclass.org/ops show the new count.
- [ ] After a course closes, renew every day's read stamp (`scripts/chain.py regreen day:<course>:<n>`, core courses too): the
      close adds a date line, and the board shows the days as changed until it is done.
- [ ] After any late fix, run the whole local check again before pushing. Three gate runs were lost to this on 2026-12-31.
- [ ] Bring main back into the lead branch.
- [ ] Hand the signed copies to the lanes, so no lane writes on old wording. Test each merge first.

## 4. Check that everything agrees

- [ ] Living pages against each other and against what happened: AGENTS, HANDOFF, ROADMAP, COURSE-RUN, SITE and the
      current push plan. A fresh agent does this well: ask for contradictions, stale lines, dead links and
      decisions that no living page states.
- [ ] Counts match: `scripts/progress.py record "<why>"` at each push close writes the lesson count into HANDOFF and ROADMAP.
      Report the number before, the number after and why. Add the push to `data/plans/push-log.csv`, and bring
      `data/plans/efforts.csv` up to date.
- [ ] Sample two or three claims of "done" and open the page behind each one.
- [ ] The other projects on this PC: unsaved or unpushed work. Report it; change nothing there.

## 5. Update the records

- [ ] `docs/HANDOFF.md`: new date, state, table of part-written courses, next steps. Move the old state to
      `docs/reviews/handoff-history-<date>.md`.
- [ ] `docs/ROADMAP.md`: "Where it stands", and any track that moved.
- [ ] `docs/agents/decisions/DESK-ANSWERS.md`: one entry for each decision made since the last reset.
- [ ] `data/plans/later.csv`: mark finished rows done, act on rows whose time has come, add what was parked.
- [ ] `docs/pipeline/kit/lessons.txt`: faults that came up again and again.
- [ ] `docs/COURSES-STATUS.md`: rebuild with `scripts/course_status.py`.
- [ ] Questions for Lemay: on the Desk with a pick, each asked once.
- [ ] Claude's memory: update what changed, delete what is wrong, keep the index short.

## 6. Clear what is left over

Look before removing. Anything that holds work found nowhere else stays, and goes on a list for Lemay.

- [ ] Pull requests: each open one has an owner and a next step; close replaced ones with a link to what replaced them.
- [ ] Branches fully in main: delete on GitHub and on the PC. Keep `lane/*`, `hold/*`, `archive/*`, and any branch that
      `reset_check.py` says to look at until someone has looked.
- [ ] Worktrees: remove with `git worktree remove`, never with force, and only when nothing is unsaved, its commits are in
      main or the lead branch, and its git-ignored files have been looked at. Copy its `_scratch` out first: git deletes
      ignored files without a word. Show Lemay the list and get a yes first, and check every folder for links that lead
      out of it (`lead-tools/clear-trees.py` does the checks for a listed set).
- [ ] Main checkout: brought up to date with GitHub.
- [ ] Disk: at least 10 percent free.
- [ ] Scratch files older than 14 days. First copy any script or brief still in use to `docs/pipeline/shared/lead-tools/`.
- [ ] Sessions started for the work: each has handed over its loose ends and is archived on Lemay's yes.
- [ ] Browser tabs, background programs and wake-up timers started during the work. Settings changed for a push are put
      back.

## 7. Report and restart

- [ ] Run `reset_check.py` again: nothing unsaved, nothing unexplained.
- [ ] Tell Lemay in one short page: what was finished, the numbers, what is still open and why, what needs a decision.
- [ ] Name the first three jobs of the next stretch, in order.
- [ ] Add to this page any step that was missed this time.
