# Course run: from a subject to finished days

Draft 3, 2026-11-20 (waterfall and day batches added 2026-12-12). The repeatable process for building any subject, core or elective, from pre-work to finished
days. PRODUCTION-PATH.md keeps the record of why the core was planned top down. Decisions behind this process,
including course shape, dose and lanes, are logged in docs/agents/decisions/DESK-ANSWERS.md.

## Principles

- **In order.** Stage by stage, grade by grade, unit by unit. Speed never buys skipped order.
- **Quality and fewer tokens first.** A slower run that avoids rewrites is the better run.
- **Nothing claims what is not written.** A job waits until the work it builds on is written.
- **The kit is frozen while it is used.** Briefs, templates and gates change only between stages, or between grades
  in stages 5 and 6.

## 1. The flow

| Stage | Made once per | Runs in this order | Hands on |
|---|---|---|---|
| 1. Pre-work | subject | one pass | standard, approach, course list, dose |
| 2. Progression | subject | bands written, then stitched | who owns each skill, seeded ledger |
| 3. Course frames, then scopes and sequences | course | grade by grade, pilot course first | units and every day in order |
| 4. Unit plans | unit | grade by grade, unit by unit | goals with exits, practice and reviews |
| 5. Section plans, plan data and keys | unit | per grade, unit by unit, unit 1 probe first | items, answers, sources, pieces |
| 6. Days | 8 to 12 days | per grade, day by day, ledger-gated | finished, checked days |
| 7. Course finish | course | grade by grade | a signed-off course |

Stages 1 to 4 plan every grade before any section is written. Stages 5 and 6 then run as a pair, one grade at a
time: a grade's section plans, then its days, then a retool, then the next grade.

**The waterfall** (Lemay, 2026-12-11). Codex runs the layers as lanes, each one grade behind the layer above: a
grade's sections start once its units and the next grade's units are green, and its days once its sections and the
next grade's sections are green. Key reads come after days (stage 5, "Keys after days"). Unit plans run in
`scripts/codex-night/unit_lanes.py`, sections and days in `scripts/codex_lane.py` (one lane per subject). Lanes skip
days that are already signed off: a signed-off day changes only by the ripple rule (DESK-ANSWERS, 2026-12-06), or by
a retrofit the owner re-signs. Courses with some days get only the missing ones (fill mode). The non-core day hold
(2026-12-12) lifts subject by subject when its proof unit passes (`proof:<lane>` in data/lanes/cleared.txt; all seven
passed on 2026-12-15).

**Retrofit lanes** (Lemay, 2026-12-15: "retrofit first, then work forward"). Written days are brought to the current
kit by `retro-<subject>[-n]` lanes, one per course, one unit a job (docs/pipeline/kit/retrofit.txt), Claude reading
two units per reader behind them. The first retrofit of every written core day finished on 2026-12-15.

**The lanes** (how they run). Each lane is a scheduled task on the owner's PC with its own worktree and
`lane/<lane>` branch; the runbook for starting, stopping and restarting them is
pipeline/shared/pc-sd-lanes/README.md; measured costs and PC gotchas are in pipeline/LANE-NOTES.md. Rules learned the hard
way:

- A lane waits on a key in `build/lanes/<lane>/WAITING` (a gate, `r2:`, `r3:`, `proof:`, `skills:`); the lead clears
  a key by a merged pull request that adds it to data/lanes/cleared.txt.
- Before a restart each worktree merges origin/main and checks the exit status; on a conflict main wins by whole
  files for the course paths. Never run a lane on a half-merged tree.
- The soft floor is the PC's `CURIO_SOFT_FLOOR` environment value (code default 1 percent): check the PC, not main,
  before saying what it is.
- The sections ahead cap is the PC's `CURIO_AHEAD` (unset or 0: no cap; Lemay 2026-12-19). At N, a lane's SEC, DATA
  and DAY jobs wait on `ahead:<lane>` while N or more sections whose days it wrote are not green (the section node or
  a day of it not held in stamp.py). The R2 units in reassess-units.txt are exempt. The wait clears itself when the
  reads reach main; it needs no cleared.txt key.
- In-lane contributor reads are the PC's `CURIO_LANE_READS` (unset: off; `1` every lane, or a comma list of lanes;
  Lemay 2026-12-19). After a SEC job, and after the DAY job that writes a section's last day, the lane runs the Codex
  contributor read (scripts/codex_read.py, pipeline/shared/curriculum/lane-reads/BRIEF.md) on the section and its
  written days that no read on their text holds. Each report part is filed in docs/reviews/<course>/ as
  `stamp-read-lane-*.md` with its read-hashes footer: `stamp.py accept` (a contributor row, never final) for a chain
  course or a FAIL, the report alone for a core course's PASS (a stamp there would show green with no Claude read).
  A FAIL gets one Codex fix round on its FIRMs and one re-read; a second FAIL stays filed for a Claude fix pass. A
  section or day a Claude read holds is never read. Reads wait at the soft floor. The lane keeps
  build/lanes/<lane>/read-queue.txt: each section it wrote that is not green, oldest first, with its state and nodes.
  On the first start with it on, the lane back-fills the reads of the sections it already wrote, oldest first. With
  it on, the ahead cap counts a section held only by a contributor read as not green.
- Day rewrites are the PC's `CURIO_DAY_REWRITE` (same values). The lane records the hashes of a section's plan and
  of its parts.csv and items.csv rows when its days are written (build/lanes/<lane>/day-plans.json); when they
  change after that, it runs a DAY rewrite job for the written days no Claude read holds, before the section's
  contributor read. Rewrites run inside the ahead cap's wait, so the cap never holds them. A section written before
  the switch takes its current hashes as its baseline.
- Fix rounds are the PC's `CURIO_FIX_ROUNDS` (default 1; Lemay 2026-12-20). At N, a contributor FAIL gets up to N
  Codex fix rounds, each followed by a cold re-read (a fresh Codex session on the same brief, no earlier report). The
  loop stops at the first clean re-read, a fix round that changes no file, a round whose FIRM count does not drop, or
  round N; the FAIL then waits for Claude. Contributor reads are never final and never turn a core node green.
  The push that began 2026-12-25 runs three rounds, then one last Codex fix from the final report with no Codex check
  after it (`CURIO_LAST_FIX`, on by default; Lemay, 2026-12-27). `CURIO_NARROW_READS` makes the first read three readers
  with one narrow job each. The mark at Claude's read is at most 1.0 serious fault a lesson. Writing a section's plan
  and days in one combined job was tried 2026-12-26, missed its marks and stays off.
- A reads-only lane runs from a `build/lanes/<lane>/READS_ONLY` file (or `CURIO_READS_ONLY`, same values as
  `CURIO_LANE_READS`; Lemay 2026-12-20). It runs no queue job, only the contributor read and fix loop over every
  section of its courses that is not green and not awaiting Claude: Claude FAILs first, then contributor FAILs, then
  unread sections, its own sections oldest first, then the others (the word `mine` in the file limits it to its own).
  It skips chain sections under a unit that is not green and units a `unit/` branch claims, waits at the soft floor,
  and ends with a summary in run.log when nothing is left.
- `CURIO_AHEAD_GREEN_PARENT=1` (Lemay 2026-12-20): a section whose unit plan a Claude read holds (a trusted final in a
  chain course) does not count toward `CURIO_AHEAD`; the cap holds under any other unit.
- `scripts/firstpass.py [--since D] [--before D] [--full]` is the measure: the share of Claude closing-read episodes
  that pass first time, by subject. Its "clean" rate also fails a first PASS whose report lists a FIRM fixed in place.
- Lanes stop softly with a `STOP` file; a hard stop of the task leaves the runner's python alive (end it by PID).
- Lane `plan-fix`, DATA and DAY jobs can turn a green unit plan or scope "changed"; the lead re-greens them with a
  short delta read (pipeline/FINAL-READS.md, "Lane runs and re-greens").
- A lane job never changes the scope's own days.csv columns, and a CLEANUP job or key prep fix never changes a page a
  read holds (Lemay 2026-12-19 and 2026-12-20). The runner puts such edits back and keeps them, committed with the
  job, in docs/reviews/<course>/: scope-proposals.csv (cells), held-proposals.csv and held-proposals/*.patch (held
  pages). A pass after the run applies or drops each one, with a read for any it applies.
- Restarting a lane is on purpose, on the owner's word for that run (docs/HANDOFF.md says what
  runs now). A STOP file in `build\lanes\<lane>\` ends a lane after its job; to restart, remove the file and start the task.

### The same five parts at every stage

1. **Make.** A writer job, built from the stage's brief and the frozen kit.
2. **Check,** in six kinds (section 3). Structure checks run first, then fresh readers.
3. **Fix.** Faults go back to the job that made them. A fault made at an earlier stage is fixed there, then swept
   (section 4). Checks re-run after the last fix.
4. **Retool.** At the stage's end, its findings go into the next stage's brief, templates and checks.
5. **Gate.** The stage closes only when its exit check passes. Scope, audience and cost decisions go to owner
   review.

## 2. The stages

### Stage 1. Pre-work (once per subject)

- **Make:** the standard in our own words and the approach; a base-text scout; the expert's lens and bar; the course
  list and course shape; the dose by band; cross-subject leans; sensitive ground.
- **Check:** standard codes are real; an expert read against sources and a second-model read; calibration (the
  expert catches at least 8 in 10 planted major faults cold); each cross-subject lean names a core skill; a
  sensitivity read where the subject needs one.
- **Fix:** one pass by the writer. Scope, audience and cost questions go to owner review.
- **Retool:** the progression brief takes the subject's lens and any new field it needs.
- **Gate:** open questions settled; calibration passed.

### Stage 2. Progression (once per subject, all grades)

- **Make:** the progression, written blind by band, then stitched; a reconcile step if older work exists; the
  subject's ledger, seeded at stage planned.
- **Check:** ownership and handoff rules; every assumed skill owned by an earlier grade, no skipped grade, and every
  cross-subject lean points to a skill taught by then; an expert cold read and a second-model read, with every
  standard placed once or excluded with a reason.
- **Fix:** one pass. A change to what a grade teaches goes to owner review.
- **Retool:** the frame brief takes the progression read's findings.
- **Gate:** progression and ledger checks clean.

### Stage 3. Course frames, then scopes and sequences (per course, grades in order)

- **Make:** the pilot course first, then each course grade by grade. Frames hold owned skills, dose, session count,
  units with reasons and the source map. Scopes and sequences hold every day in order, the checks and the calendar
  fit.
- **Check:** calendar, readiness and day-kind rules; frames read side by side through the grades; expert and
  second-model reads, with every owned skill in a unit; day counts match the dose and checks are spaced.
- **Fix:** one pass per course. After the pilot's reads and fixes, the brief is frozen for the subject.
- **Retool:** the unit brief and template take the frame findings.
- **Gate:** owner approves the subject's baseline (scope changes only).

### Stage 4. Unit plans (per course, grades in order, units in order)

- **Make:** each goal names its exit kind (produce or recognize, matching the goal's verb), a practice shape that
  differs from the exit, and review entries pointing at earlier ledger rows. Hand-backs, materials and reserved
  examples are written as data. Field 8 names each key moment's ideal instrument by its id in data/instruments.csv,
  or as a new one with a row in the course's tool-asks.csv (AGENTS.md, "Tools are named from the instrument list").
  The ledger gets the unit's rows at stage planned.
- **Check:** unit structure, with every goal holding an exit and a practice of a different shape; review entries
  point at real earlier rows and hand-backs have both ends; a fresh read across each grade's units; an expert read
  per unit. The lead reads `scripts/spacing.py <course>` (do owned skills come back after their unit?) and puts a
  skill that never returns into the fix.
- **Fix:** one fix per unit.
- **Retool:** the section brief, the day skeleton and the shape checks.
- **Gate:** none beyond each unit plan's own final read, which checks what the grade below teaches (no subject-wide
  units review or owner approval: unit plans change during section and day work, so a snapshot goes stale).

### Stage 5. Section plans, plan data and keys (per grade, units in order)

- **Make:** section cuts, then section plans a unit per job, then plan data per unit (items, wrong answers, sources,
  pieces, materials, hand-backs). In a subject's first grade, unit 1 goes all the way through days first (the
  probe).
- **Check:** plan structure, one-ask items, shape notes and cold check words; every review note matched to the
  ledger stage, with anything still planned marked "planned only"; a fresh read of the grade's plans; a fresh key
  read per unit that solves every check item cold and checks facts against sources. Exit box items count as check
  items. The read is made and recorded with scripts/keyread.py. Its recorded result is the status: a report file
  alone is never a pass. A source page an agent could not open
  (a 403 or bot wall) is kept as "browser check", and the lead opens every such page in Claude in Chrome at the
  grade's close (standing rule, 2026-11-22).
- **Fix:** one fix job after the plan read. It corrects the unit plans as well as the section plans.
- **Key loop** (social studies K to 4, 2026-12-08; measures and lessons in reviews/key-read-efficiency.md):
  1. Prep before any read: printed items and keys built from items.csv (scripts/keypages.py), each item printed on its
     own day's per-child page (scripts/printday.py), the blind-read prep checks (scripts/keyprep.py), a dry
     `keyread.py pack` per unit, and a `--directions` sample for any item that scores a real record. Add the course to
     each script's COURSES so the gate keeps it clean.
  2. Round 1 reads every item (`all`), one fresh reader per unit (small runs batched two or three units to an agent).
     Every job carries the blocking bar from round 1: a fault blocks only if the key marks right wrong or wrong right,
     the task cannot be done from what is given, or something gives an answer away; overlap, edge cases and wording are
     small. Readers use the Read tool and the named commands only, and solve art described in words from its words.
  3. The lead reviews the report; one fix job corrects every copy of each item (scripts/itemcopy.py), quoting the
     days.csv goal and plan line before changing what an item scores (never align down).
  4. A page delta read of the fix diff, both ways (`keyread.py ctx`), before any blind reread: it catches most
     fix-induced faults and settles the pages, so per-item stamps keep every item the fix did not touch.
  5. A fresh reader solves only the changed and unread items. Repeat 3 to 5 until the unit passes. A unit still
     failing after round 3 gets a lead review of its open faults (a tripwire, not a cap): taste-level calls become
     small faults with reasons, real faults are fixed and re-read.
  6. At the end, re-green the unit and section plans the fixes touched, once, by delta reads (`stamp.py line "delta
     <node>"`), not after every round.
- **Retool:** after the probe only; then the kit is frozen for the grade.
- **Keys after days** (Lemay, 2026-12-11; kit 18): a unit's key read runs after its days, on the printed day pages,
  after the KEYPREP step. A unit's own days do not wait for its key pass, but the next unit does
  (Lemay, 2026-12-22; AGENTS.md, "Keys before new units", with its exception for the push); a Codex key read is a contributor read, and Claude's key
  loop turns the unit green. Queues made before kit 18 keep the old order (key read first; days wait for its pass).
- **Gate:** the plan read has passed, and `python -X utf8 scripts/keyread.py status <course>` shows a pass for every
  unit. A passing unit has every check item marked read as it now stands, and nothing open. Passes recorded before
  2026-11-30 rest on their older reports. A failure in a gate's baseline is known, not fixed.
- **Runner:** stages 5 and 6 run unattended in `scripts/codex_lane.py`, one lane per subject (the waterfall, section
  1). The older section runner ([pipeline/SECTION-RUN.md](pipeline/SECTION-RUN.md), scripts/section_run.py) is
  retired; it has not run since 2026-11-27.

### Stage 6. Days (per grade, in order)

**Standing picks** (the lead, 2026-12-21, under Lemay's delegation): ELA grade 5 unit 4 scores one piece per child and
checks the rest in class; social studies grade 5 uses the three marks (shown, with help, not yet seen); a Respond day may
close on its readiness check; a rehearsal day needs no exit. The last two are marked in days.csv, so the checker allows them.

- **Make:** 8 to 12 days a job from the skeleton (4 to 6 until 2026-12-12; `coursegen.py --day-min/--day-max`,
  queues made before then keep their old batches). A job starts only when its ledger gate is open, and it moves its
  ledger rows to stage written.
- **Check:** lesson structure, one-ask items, exit slot and marking time, turn-taking time, review claims and
  copied exit text; the lead's targeted check at every hand-back; at grade close, a sample read of 10 days by two
  fresh readers.
- **Fix:** small fixes go to the same writer, resumed. Faults across days go to one cleanup job at grade close,
  which also works the course's baselined gate lines down (the known debt, 4.L). After it is committed, the lead runs
  `gate.py --course <course> --record`, which writes the course's failing count to data/plans/debt.csv, so each grade
  close shows whether the debt shrank. At grade close the lead also reads `scripts/spacing.py <course>` (gaps, and
  words taught once and never used again) and logs what it finds in the grade report. The lead also adds the sample read's measures to data/plans/pass-marks.csv
  (`scripts/pass_marks.py add`: days sampled, serious faults a day, wrong keys, tokens a day; a measure not
  recorded stays blank) and moves the days' version lines (`scripts/day_version.py <course> grade-read <date>`),
  then runs `scripts/chain.py regreen day:<course>:<n>` for each day, or every page of the grade shows as changed since
  its read (missed on math grade 2, 2026-12-23).
- **Key check:** new day pages and the cleanup make read items unread. After the cleanup, new readers solve every changed
  item, and the course check items (C) if there are any. Every unit must pass again before the retool stop.
- **Retool:** the grade report's findings go into the kit, and the next grade runs on the new version.
- **Gate:** every unit and C passes in scripts/keyread.py, pass marks met (section 5), then the next grade's stage 5.

### Stage 7. Course finish (per course)

- **Make:** the course's checks read as one assessment plan; a coherence pass over units and seams; art and voice; the
  course's tools from its asks (`scripts/instruments.py demand`), key tools first, by ROADMAP Track 1's order.
  English learner supports are not made here: they are made in the lesson (APPROACH principle 9, section plan
  field 9, the day's sentence frames).
- **Check:** the cross-grade continuity pass (section 4); a whole-course cold read against the rubric, which also
  checks that every section fills field 9 and every day prints its frames (a gap goes to the fix pass); final
  sensitivity and safety reads.
- **Fix:** one fix pass.
- **Gate:** owner sign-off, then `scripts/day_version.py <course> signed-off <date>`, so each day file says it.

## 3. The six kinds of check, by stage

| Check | 1 Pre-work | 2 Progression | 3 Frames | 4 Units | 5 Section plans | 6 Days | 7 Finish |
|---|---|---|---|---|---|---|---|
| Structure | standard codes are real | ownership and handoff rules | calendar, readiness, day kinds | every goal has an exit and a different practice | one-ask items, shape notes, cold check words | exit timing, turn-taking time, review claims | all checks re-run |
| Continuity | leans point to core skills | assumed skills taught earlier; no skipped grade | frames read through the grades | reviews point to real earlier work; hand-backs have both ends | review notes match what is written | each job waits until what it builds on is written | cross-grade pass confirms every review claim |
| Content and accuracy | standard checked against sources | every standard placed once; expert and second-model reads | expert and second-model reads | expert read per unit | every item solved cold; facts checked against sources | lead check at hand-back; sample read | whole-course read against the rubric |
| Teaching | approach fits the ages | models come before use | dose and spacing of checks | exit matches the goal; practice differs | fresh read of the grade's plans | lead check; sample read | coherence across units |
| Sensitivity and safety | sensitive ground named | | | where flagged | where flagged | where flagged | final read |
| Cost | tokens for the stage | tokens for the stage | tokens per course | tokens per unit | tokens per unit | tokens per day and per minute | tokens per course |

Every reader is a fresh agent.

## 4. Fixing where the fault was made, and sweeping

Every finding is logged with two stages: the stage that found it and the stage that made it.

- **Made in this stage:** fixed by the job that made it.
- **Made in an earlier stage:** fixed in that stage's work, then swept: the same fault is looked for in every piece
  of that earlier stage not yet used. If a brief or template let it through, that tool is retooled too.

Example: a day's practice shares the exit's shape because the unit plan set it. The day and its plan are fixed (the
practice changes, never the exit), every unused unit plan is swept for the same clash, and a shape check is added
at stage 4.

At the end of a subject, the cross-grade continuity pass re-runs the ledger check across all grades and confirms
every review claim against the written day, with one fix job per grade for whatever moved.

## 5. Pass marks for every grade's days

- Serious faults under 1.0 a day.
- Wrong answer keys rare.
- Skills taught as new when an earlier grade taught them: rare.
- About 60k tokens a day or less, also reported per minute of class.
- Each grade close's measures are one row of data/plans/pass-marks.csv, shown on the Dashboard's quality panel.

Planning stages report tokens per stage, so the cost of planning each subject becomes known.
