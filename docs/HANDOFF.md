# Handoff: the current state

Where the work stands and what to do next, as of 2026-12-21 (re-baselined after the burn: three days of Codex lanes
writing days with Claude final reads, 2026-12-19 to 12-21; every lane soft-stopped at 14:12 MST on 2026-12-21, on
Lemay's word, not permanent; the burn's work sits on the lane branches until their pull requests land; everything
parked during it is one list, [reviews/post-burn-backlog-2026-12-21.md](reviews/post-burn-backlog-2026-12-21.md)). A new session starts at "How to start" below. The reasons behind
decisions are in the decision log,
[agents/decisions/DESK-ANSWERS.md](agents/decisions/DESK-ANSWERS.md). If another page disagrees with this one, find
which is stale, fix it and say so.

Where every kind of file lives and who writes it: [../data/homes.csv](../data/homes.csv) (`scripts/homes.py kind <path>`). How to make a change that reaches past one day: [CHANGES.md](CHANGES.md).

## The push from 2026-12-22 13:00 MST: Claude only

Lemay, 2026-12-22: Claude only, on the new models, with Sonnet writing if it holds up. Codex lanes stay off until Lemay's word.

| Job | Model |
|---|---|
| Writing days | Opus 5.6, for now (the test in step 3) |
| Fixes from a reader's exact list, table and data edits | Sonnet 5.6 |
| Cold final reads, unit plans, sensitive history, hard calls | Opus 5.6 |
| Copying, filing, simple checks | Haiku 5.5, or a script |
| A second opinion on a big design choice | Fable 5.2, sparingly |

The final reader is never the writer.

**Restart here (written 2026-12-22, about 17:45 MST).** Usage may run out around midnight, and Lemay resets it in the
morning. Every stream was asked to push its work and put a "Restart here" block at the top of its own state file,
`S:/CurioClass/_scratch/push-2026-12-22/state/<stream>.md`. In the morning: read those blocks, run `git status` in each
worktree, and reread anything half-written before building on it. Then, in order: (1) the open pull request and the next
train (landing); (2) ELA keys for grades 3 to 5 (kindergarten to grade 2 pass); (3) the other keys;
(4) new units. One card for Lemay is open on the Review Desk, `q-tools-forward-1`.
At about 21:45 every written unit of ELA K to 5, math K, 1 and 3, science K to 6 and social studies K to 5 passed its key read,
course checks included, and so did ELA grade 6 unit 1, math grade 4 units 1 to 8 and World Geography I units 1 to 9. Open: ELA
grade 6 unit 2 (days 41 to 43 need page reads first); math grade 2 unit 1 (held); science 7 unit 6; World Geography unit 10; and
ELA grade 11, US history I, World history I and Algebra II, which wait for days that are not written.
**Landing, as of 21:45:** PR 1892 (`lead/morning-4`) is open with auto-merge on. Next: `lead/next-1` (ELA 4 and 5, science
course checks, science 7 unit 5), its checks running. Then math K, 1 and 4 (`lead/push-math`, ready note to come), World
Geography I, and `lead/side-reads-13` (ELA 6 and 11; this branch), which first needs `lead/push-ela-grade-5` merged in and two gates.
**Morning order:** (1) look at PR 1892 and main's gate; (2) read "Restart here" at the top of each
`S:/CurioClass/_scratch/push-2026-12-22/state/<stream>.md`; (3) `git status` in each worktree and reread anything half-written;
(4) open `lead/next-1`; (5) start the streams again. ELA starts with L244: about 105 of 160 grade 4 days ask for over 15 minutes
of marking after class; pilot on days 81 to 86 and 160, then the whole grade, and a rule line for AGENTS.md.
**Dashboard:** 19.8% of all pieces done before the push, 22.9% after PR 1891 (`dashtally.py` in the same folder counts it).

The work is split into ten sessions; who owns what, and the rules they share, are in
[pipeline/shared/plan-docs/2026-12-22-push-streams.md](pipeline/shared/plan-docs/2026-12-22-push-streams.md).

1. Check that PR 1882 and PR 1881 (health) merged; both had their gate findings fixed on 2026-12-22 about 12:10.
2. Finish what is half done (the list in the next section).
3. Test Sonnet 5.6 as the writer on science 7 section 3.2. An Opus 5.6 reader checks 3.1 and 3.2 the same way, not told who
   wrote either. Compare the faults found and the total tokens, fixes included.
   First result, 2026-12-22: Opus writes, Sonnet fixes. The later count is closer than the first comparison: about 1.2 hard
   faults a day in Sonnet's one section, about 0.9 in Opus's ten batches. One section is too few to settle it, so
   Sonnet writes one more, with the ten added checks in its brief. Count: `S:/CurioClass/_scratch/push-2026-12-22/SONNET-VERDICT.md`.
4. If Sonnet holds up, it is the main writer: several writers on different courses, only as many as the Opus readers can
   keep up with. If not, Opus writes and Sonnet does the fixes.

**A unit's key pass does not cover course check days** (found 2026-12-22, later.csv L238): `keyread.py count` lists their
unread questions, about 1,250 of 1,720. Read them with `keyread.py pack <course> C` before calling a course done.

**Answer keys come before new units** (Lemay, 2026-12-22). On 2026-12-22 only 74 of 225 written units had a current key pass
(65 failed, 43 incomplete, 35 never read, 8 changed). Each stream finishes the units it has started, then clears its keys;
the arts unit plans go on. The live count: `python -X utf8 scripts/keyread.py count`.

Nothing in tools is built, removed or reshaped until every unit plan is written and Lemay approves a design
(Lemay, 2026-12-22).

## Started early, 2026-12-22 morning (read before starting the push)

Work stopped about 09:25 MST, before the reset. State notes: `S:/CurioClass/_scratch/curriculum-2026-12-22/STATE-*.md`.
Nothing on a `wip/` branch or marked "WIP, unread" has had a reader; do not merge it before one.

- **This branch, PR 1882:** reads and key fixes for the courses worked on 2026-12-22. Its gate failed (run 51108412031) on
  three findings, all fixed in the commit that adds this line: (1) social studies 4 `u06-5/key-teacher.md` was stale after
  an items.csv key edit, so `keypages.py build` was run (run it after every key edit); (2) science 2 day 61's exit
  question changed after sign-off, the day was read again and only its mark refreshed (`day_version.py stamp` re-dates
  every day of a course: keep only the rows really read); (3) `lint.py` counted "colours" inside a file path, and now
  skips full paths, as `us_spelling.py` already did. Next: see that its gate passes, then merge.
- **J1, lesson pages with missing questions:** `lead/j1-publishing`, no pull request. Next step is at the end of STATE-J1.md.
- **J4, lane work:** math landed (PR 1880). Health (PR 1881) failed on one line, a quote mark saved as "?" in
  `u09-1.md`; fixed 2026-12-22 about 12:10, main merged in cleanly, auto-merge on, new gate running (worktree `_work/j4h`). Then `lead/j4-sel` (no pull request), library 1410, PE 1580.
- **J5, wrong facts:** `lead/j5-facts`, no pull request. The social studies 5 check ran; science 6 was stopped. New reads
  are due for social studies 5 section 7.2 with day 103, and science 6 section 4.2 with day 100.
- **D1, science 7 section 3.1 (days 42 to 46):** read and passing on `unit/science-grade-7-u03`. It lands with the rest of
  unit 3, because the course gate fails while days 47 to 66 have no items.
- **D2, world geography section 5.4 (days 68 to 70):** `unit/world-geography-and-ancient-civilizations-i-u05`, unmerged.
- **World geography test lengths:** `unit/world-geography-i-test-lengths`. Units 4 and 7 are cut to fit but unread; unit 5
  stopped part way (last commit).
- **Half-done key fixes:** `wip/key-fixes-2026-12-22` has social studies 4 units 1, 2 and 4, computer science
  kindergarten, and the first science 4 plan edits. English language arts 3 keys were not changed.

## State now (re-baselined 2026-12-21, after the burn)

The 2026-12-16 state is [reviews/handoff-history-2026-12-16.md](reviews/handoff-history-2026-12-16.md); older dated entries are in [reviews/handoff-history-2026-12-02.md](reviews/handoff-history-2026-12-02.md) and
[reviews/handoff-history-2026-12-01.md](reviews/handoff-history-2026-12-01.md); the 2026-12-04 state is in git.

- **How work lands.** Nothing pushes to main. Units are claimed with a `unit/<course>-uNN` branch, lanes push
  `lane/<subject>` and `lane/sections-<subject>`, other lead work goes on `lead/<topic>` or a session's `claude/`
  branch, outside work on `outside/<issue>-<name>`; each merges by pull request once its `gate` check shows 0 new
  failures (AGENTS.md, "Who commits"). Open pull requests with auto-merge on; the gate takes about 25 minutes. The
  lead merges with admin override when the review rule blocks. Every passing push to main deploys
  (.github/workflows/site.yml); no course is shown yet (course_pages.SHOWN_COURSES is empty), and science K to 3 go
  live first, on Cory's word.
- **Green means read, and only Claude turns a layer green** (AGENTS.md, "Reads and stamps"; how final reads run:
  [pipeline/FINAL-READS.md](pipeline/FINAL-READS.md)). Layers align up. Layer work goes serially up through the
  grades, lowest first (Lemay, 2026-12-08).
- **Every progression, frame and scope and sequence of every active course is green** (2026-12-03 to 12-08), by
  Claude final reads. World languages stay shelved (no ASL reviewer; the NCSSFL/ACTFL paraphrase question unasked).
- **Unit plans are written in every active subject.** The four core subjects went green on 2026-12-07 and 12-08 (PRs
  #623, #629, #635 to #639, #651; open items in
  [reviews/unit-reads-open-items-2026-12-07.md](reviews/unit-reads-open-items-2026-12-07.md)). The six core electives
  (precalculus, calculus, statistics, earth and space, environmental science, psychology) got Codex-written unit plans
  on 2026-12-12; Claude final-reads them (PRs #1149, #1241; they are not chain courses, so their reads are filed
  without `--final`). The chain subjects' unit plans came from the Codex unit lanes (2026-12-10 to 12-12) and Gemini
  (Arts and Music), each turned green by a Claude final read. A few units in each subject are changed or waiting for
  a read: live counts are on curioclass.org/ops, not here.
- **Social studies section plans, K to 5, one grade at a time** (thread "Green the social studies K-5 section
  plans"): K to 5 green (PRs #654, #659, #663, #664, #665 and grade 5's PR); every unit's key read passes in K to 4 and in grade 5
  units 1 to 3. Grade 5 units 4 to 10 wait for day writing before their key reads (Lemay's choice).
  The key loop and its prep checks are in COURSE-RUN.md stage 5; measures in
  [reviews/key-read-efficiency.md](reviews/key-read-efficiency.md); open items in
  [reviews/ss-sections-open-items-2026-12-08.md](reviews/ss-sections-open-items-2026-12-08.md).
- **The open issue workflow covers all work outside the core four** (Lemay, 2026-12-08). Every subject outside math,
  science, ELA and social studies runs as a course chain (`chain.ON`; AGENTS.md, "Course chain"); its issues are made
  lazily and serially, each with "Files in scope", and carry `outside-ok` once their layer has a brief. Outside pull
  requests merge on the gate alone; its "Outside scope" step (PR #662) fails any file the issue does not list.
  Tools, Recess and site work take hand-written `outside-ok` issues.
- **Arts and Music is Gemini's** (written from open issues; Claude's final reads run without asking since 2026-12-10).
  Every arts unit plan is green (Claude final reads from the PC, 2026-12-17: all 132 grades K to 2, 3 to 5 and 6 to 8
  units in visual arts, dance, media arts, music and theater, with fix passes re-read cold). The frame and days.csv
  fixes and Cory's six owner calls were all made and re-greened the same day; the record is
  [reviews/arts-final-reads-open-items-2026-12-17.md](reviews/arts-final-reads-open-items-2026-12-17.md). Keep arts out of Codex queues. The other chain subjects build from the generic kit
  (data/kits/subjects.csv, `scripts/kit.py`; PR #687).
- **Codex lanes** (COURSE-RUN.md, "The waterfall" and "The lanes"): scripts/codex_lane.py on the owner's PC, one
  scheduled task (`CurioSD-<lane>`) and one worktree (`_work\lanes\sd-<lane>`) per lane, pushing `lane/<subject>`.
  Runs so far: the waterfall (2026-12-11 to 12), the retrofit run (2026-12-15 to 16) and the burn (2026-12-19 to 21:
  the approved plan and runbook are [pipeline/shared/plan-docs/2026-12-19-burn-plan.md](pipeline/shared/plan-docs/2026-12-19-burn-plan.md)).
  In the burn, math and ELA ran their normal process; science, social studies (WGAC-I), SEL, PE, health, CS, CTE, ELD
  and library wrote under green unit plans with a Codex contributor read and fix rounds before each Claude final
  read, until the Codex pool's soft stop (science, social studies and SEL paused at 2 percent). Claude's final-read
  first-pass rate since 2026-12-20 was about 61 percent against a 57.3 percent all-time baseline (scripts/firstpass.py).
  **Now:** every lane is soft-stopped (2026-12-21, 14:12 MST): a STOP file sits in each `build\lanes\<lane>\`, every
  runner has exited and every last job is pushed; the retro and CurioUnits tasks stay disabled. Each lane's last job
  and wait: [pipeline/shared/pc-sd-lanes/END-STATE-20261221.md](pipeline/shared/pc-sd-lanes/END-STATE-20261221.md).
  The Codex pool resets Saturday 2026-12-26 at 15:17 MST. Lanes restart only on Lemay's word: delete the STOP file,
  then `Start-ScheduledTask CurioSD-<lane>`. Lane pull requests (close-out, evening of 2026-12-21): science #1865, CS
  #1415 and CTE #1840 merged; library #1410, SEL #1859, social studies #1828, PE #1580, health #1839 and math #1833
  went on auto-merge with fixes pushed (any that failed its gate waits for the next session: check `gh pr list`
  first). Held on purpose: ELD #1581 (re-checks under its changed K to 2 scope, L222) and ELA #1652 (needs-text
  items, L224). Cut out to land and kept on `hold/*-uncut-2026-12-21` branches: 8 unread PE and health sections
  (L221) and unused math and ELA pieces (L223). Lane costs and PC
  gotchas: [pipeline/LANE-NOTES.md](pipeline/LANE-NOTES.md).
- **The lesson day shape and engines** (Lemay, 2026-12-14; docs/courses/ENGINES.md, LESSON-DAY.md "The day
  shape"): a day is blocks (ELA K to 5 runs two); each block runs an engine (math `explicit`: Warm-up, Teach,
  Together, On your own, Partners, Exit ticket; 17 more, among them ELA 3 to 5 `skills`); every part name starts with
  a role word; four invariants per block (Warm-up, a `Show:` line, a solo floor, an Exit ticket). scripts/dayshape.py
  v2 reports it (`report --triage`, `shape --course`). KIT-VERSION 20. Gates (ENGINES.md, "Reassessment gates"): R1
  passed 2026-12-15; R3 passed and the retrofit ran; R2 passed for science and social studies, then for math and ELA (2026-12-19;
  data/lanes/cleared.txt); every non-core subject's proof unit passed (`proof:<lane>`), which lifts its day hold; R4
  (the grade 2 teacher's review and one full grade) is open. Science K to 3's 328 days were retrofitted, final-read and
  re-signed off on 2026-12-16 (PR #1670, Lemay's pre-approval). ELA 3 to 5 Skills content is built and read for grades 3 to 5 (`skills:<course>`;
  grade 5 on 2026-12-20).
- **Owner calls are delegated** (Cory, 2026-12-02): Claude decides triage owner calls, rigor first, then the cheaper
  option; only foundational ones (course structure, what a course is for, policy) go to Cory.
- **Soft reference year** (Lemay, 2026-12-07): docs/courses/CALENDAR.md is the shared 160-day grid,
  scripts/school_year.py the report-only day budget and late cross-subject lean flags, shown at /ops/year/. Never a
  gate.
- **Shared word list** (data/plans/vocabulary.csv): seeded for every band (later.csv L130); word marks go into a day
  only at its next edit or read.
- **One source for answers:** science K's exit and assessment keys are built from items.csv (scripts/keypages.py);
  other courses convert when they reach key reads (social studies K to 4 done).
- **Science K, the go-live pilot:** open are the K and 1 progression re-reads, the readers' optional
  days.csv and items.csv data fixes and the older unit plan minute tables (PR #1670 reports), and the picture art (manifest data/art/science-kindergarten/manifest.csv, 369 pictures; none on main
  yet). **Science grade 2:** three drawn cards for a blind read (issue #353, `outside-ok`).
- **Math** (burn, 2026-12-19 to 21): grade 1 days 1 to 160 on main; grade 2 days to 160 and grade 3 days to 159 on
  lane/math, grade 3 final-read through day 148 (units 5 to 8; the unit 6 recall fact is 6 x 6, the lead's call).
  Math grade 2 section 6.5 (day 110, written) waits for its Claude read when budget allows (Lemay, 2026-12-21).
- **ELA** (burn): grade 4 days to 156 and grade 5 all 160 on lane/ela, grade 5 final-read through day 156; grade 6's
  core texts are written and its unit plans 1 to 4 had a Codex read when the lane stopped. ELA grade 5 unit 4 asks
  about 43 hours of after-class marking over days 150 to 153: an owner call (later.csv L219).
- **Science grade 7** (41 days on lane/science), **social studies grade 5** (160) and **WGAC-I** (66) moved in the burn
  and paused at the Codex soft stop.
- **Math grade 2 unit 1** (draft PR #1324): 19 days in the day shape, written for a grade 2 teacher's review (the
  review that started the day shape, 2026-12-13). Cory sent her the second draft on 2026-12-21; the fix pass waits
  for her feedback (later.csv L213), then the key loop and a final read. Packets: docs/pipeline/shared/curriculum/math-grade-2-unit-1-review/.
- **Work board:** curioclass.org/ops, rebuilt from main on every push by .github/workflows/ops.yml (scripts/ops_board.py to R2, served by worker/index.js; noindex, unlisted), not by the site deploy. Hatched blue cells (h) are Codex-read but held by the chain; the bubble says which grade or layer they wait for.
- **Accessibility:** scripts/a11y scans the key pages in CI (`--strict`, not a required check).
- **Funding outreach** is active and the owner sends everything. Funding files stay out of this public repository: docs/funding/ moved to the owner's PC archive on 2026-12-12 (it remains in git history).
- **Parked:** later.csv, open rows. Older paused work is described in the history files.

Courses run by [COURSE-RUN.md](COURSE-RUN.md); [PRODUCTION-PATH.md](PRODUCTION-PATH.md) is the record of why the four core subjects were planned top down, one layer at a
time, before more days are written.

- **Progressions** (step 1): done for all four core subjects, K to 12, in data/progressions/.
- **Course frames** (step 2): done for all 52 core courses (docs/courses/<course>/frame.md, totals in
  data/plans/frames.csv). Baseline 1 is closed. The after-core frames were done 2026-11-26 (117 courses framed).
- **Scopes and sequences** (steps 3 and 5): all 52 written, read by the expert and by Codex, fixed and through a
  structure pass (docs/courses/<course>/scope-and-sequence.md, data/plans/<course>/days.csv). The scope gate prints
  no rule 2 notes (social studies fixed 2026-11-15, later.csv L28).
- **Unit plans**: all four core subjects green (2026-12-07 and 12-08, above). Brief templates: docs/pipeline/shared/curriculum/<subject>-unit-reads/BRIEF.md ([pipeline/FINAL-READS.md](pipeline/FINAL-READS.md)).
- **Section plans and days**: the ladder runs wrote section plans and days for science K to 3 (328 days) and social studies and ELA K to 3 (1,056 days), all fixed and gated (above); the waterfall lanes (2026-12-11 and 12) wrote sections and days for math K, social studies grade 4 and the start of ELA K and science K, and sections up through the grades in the other subjects; the probe sections (US History I 5.2, World History I 3.4, science grade 5, Algebra II, ELA grade 11, science grade 7) have section plans only or a few days. Grade 4 math's older plans and 48 days, made under the retired pilot plan, are held for math's units (PRODUCTION-PATH; rework list in L13). The older Codex draft days (math kindergarten, science grades 4 and 5, social studies grades 4 and 5, part of ELA grade 4) were retired as drafts on 2026-12-08: each grade's section run writes its days fresh, and the drafts stay in git.
- **The site**: live but not marketed (two gates since 2026-12-21: tools once the tools study names them, courses by the older rule; ROADMAP Track 4). scripts/course_pages.py builds hidden course and unit pages for all 52 core courses
  (`SHOWN = False`); the design is [SITE-DESIGN.md](SITE-DESIGN.md). Day pages will be one source file per day,
  published as one page per section with each day as an anchor (settled 2026-11-15, see DESK-ANSWERS).
- **Tools** (on hold for the tools study since 2026-12-21, nothing built, removed or reshaped; before that rebuilt around demand, Lemay 2026-12-09; ROADMAP Track 1): the old catalog is a parts bin, never a
  queue. data/instruments.csv (129 instruments, scripts/instruments.py) is what days and plans may name; the gate's
  `instruments` step binds, and a writer brings in a new tool with one row in data/plans/<course>/tool-asks.csv. The
  demand table and the held "asks may be missing" units are data/plans/instrument-demand.csv and instrument-gaps.csv.
  Recess games are active (Lemay, 2026-12-02) and take outside work through `outside-ok` issues. Live tools stay live
  and claim no course coverage (BASELINE rule 26).

By course: [COURSES-STATUS.md](COURSES-STATUS.md) (generated; never edit by hand). By step: the Desk Dashboard's
plan flow, drawn as the seven stages of [COURSE-RUN.md](COURSE-RUN.md) for all 118 active courses (core bright,
core electives and other subjects faint), node states in data/plans/flow-status.csv. Parked work: data/plans/later.csv.

## Next steps, in order

The working plan is [pipeline/shared/plan-docs/2026-12-22-forward-plan.md](pipeline/shared/plan-docs/2026-12-22-forward-plan.md)
(approved by Cory, 2026-12-21): its job queue, working rules and stop signs. Every course still runs by
[COURSE-RUN.md](COURSE-RUN.md), lowest grade first.

1. **At the Claude reset (2026-12-22, 13:00 MST):** start the jobs by hand from
   [their briefs](pipeline/shared/plan-docs/2026-12-22-job-briefs.md) ("Start order"). Seven lane pull requests have
   merge conflicts; auto-merge is off on the two held ones (ELD #1581, ELA #1652).
2. **Kit 21 is written** (pipeline/kit/voice.txt, `scripts/kit21.py`)**:** one pilot section each in science 7 and World Geography I, then widen. ELA 6 waits for
   the ELA lane to land; math 4 waits for the math lane to land and grade 3 to close.
3. **Beside the writing:** the backlog's course fixes, one pass per course (later.csv L216, L217).
4. **At the second pool:** close open work, write the one-page result, bring Cory the tools study.
5. **Codex lanes restart** after 2026-12-26, 15:17 MST, on Cory's word (COURSE-RUN.md, "The lanes"): remove the STOP
   file, merge main into the worktree, start the task. Then the held pieces come back (L221, L223).
6. **Key reads after days** (kit 18): a Codex contributor key read per unit, then Claude's key loop (COURSE-RUN.md
   stage 5) turns the unit green.
7. **Science K to 3 to live:** every node is green (PR #1670); picture art made and checked (the curriculum-wide image
   pass, L211), then the owner's word to add them to course_pages.SHOWN_COURSES. Live course pages stay noindex until
   all curriculum is written.
8. **Before any course goes live:** the watch items in later.csv L101 and the course's stage 7 finish.

**Lead's calls on the backlog's open questions** (section A, under the delegated owner calls): ELA grade 5 unit 4 is
redesigned to one scored piece per child, with the rest checked in class; social studies grade 5 uses the three marks
(shown, with help, not yet seen); a Respond day may close on its readiness check, and a rehearsal day needs no exit,
marked in days.csv so the checker allows it; math grade 2 unit 1 stays as it is until the reader's feedback (L213).

## How to start

Read [AGENTS.md](../AGENTS.md), then COURSE-RUN.md, [GLOSSARY.md](GLOSSARY.md), the decision log and
[BASELINE.md](agents/decisions/BASELINE.md). The pipeline guide is [pipeline/README.md](pipeline/README.md).
Everything a session needs lives in this repository: briefs, filing scripts, job packets, runners and markdown
snapshots of the plan docs are in [pipeline/shared/](pipeline/shared/README.md) (moved from the cloud project's files
on 2026-12-17). Put new ones there, never only in a project folder or a chat. Lane costs and PC gotchas:
[pipeline/LANE-NOTES.md](pipeline/LANE-NOTES.md).

The folders (the truth is the GitHub repository, branch `main`):

| Folder | Branch | Who works there |
|---|---|---|
| `S:\CurioClass` | `main` | The owner's PC checkout (Lemay-PC): the Codex readers read it, so it stays on main and is never edited while they run |
| `S:\CurioClass\_work\` | none (git-ignored) | The PC's working files: lane worktrees (`_work\lanes\`), the job Python (`_work\tools\`). Moved here on 2026-12-12 from `S:\CurioClass-lanes` and `S:\CurioClass-tools`; an older note may still name those. Lane scripts and the lane runbook: `_scratch\sd-lanes\README.md` |
| `S:\CurioClass-sources` | none | Base texts and references (AGENTS.md); stays where it is |
| `S:\CurioClass-archive` | none | Set-aside files; anything needing deletion moves to `<what>-<date>\` here |

Work is committed on a `unit/`, `lane/` or `lead/` branch and reaches main only by pull request (AGENTS.md). Cloud
sessions work in their own clone; lanes on the PC use their own clone roots. Commit only your own files.

## Doc map: which doc owns what

Each rule lives in one doc. Dated reports go in docs/reviews/. Retired docs leave the repository for S:\CurioClass-archive
(INDEX.csv); docs/archive/ holds only the old roadmap histories. A doc kept for its links but no longer followed
carries a "Record" banner at its top (2026-12-21: BUILD-PLAN, BUILD-BOARD, CONSOLIDATION-PLAN, GREEN-PLAN,
PRODUCTION-PATH and the pre-lane pipeline notes).

| Doc | Owns |
|---|---|
| AGENTS.md | Rules for every worker: commits, turns, the folders, house style |
| docs/HANDOFF.md | Current state, next steps, standing facts, this map |
| docs/VISION.md | The north star, the pillars, how the site talks, what we will not do |
| docs/FOUNDATION.md | Purpose, who it is for, the promises, the bar, how work is checked |
| docs/ROADMAP.md | The one plan: tracks and their status |
| docs/PRODUCTION-PATH.md | Why the core was planned top down, layer by layer (a record; COURSE-RUN.md is how courses run now) |
| docs/COURSE-RUN.md, docs/pipeline/ | Running a course through the pipeline; the pipeline kit and guide |
| docs/APPROACH.md, APPROACH-MATH/ELA.md | How Curio Class teaches; which standards and why; per-subject approach |
| docs/RESEARCH-BASIS.md | The research behind the design, as a paper; published in the Front Office (/front-office/research/) |
| docs/APPROACH-SOURCES.md | The sources behind the approach and their access notes |
| docs/ADOPTION-BAR.md, ADOPTION-BAR-SUBJECTS.md | The adoption bar and each subject's standing against it |
| docs/RUBRIC-*.md | The rubrics the reads score against |
| docs/GLOSSARY.md | Our words for our things |
| docs/agents/decisions/BASELINE.md, DESK-ANSWERS.md | Cory's standing calls; the append-only decision log |
| docs/COURSES-STATUS.md | Generated course status (course_status.py); never edit by hand |
| docs/BUILD-BOARD.md | Generated board of the retired tool waves (board.py): a record until tool work resumes |
| docs/SITE.md, docs/SITE-DESIGN.md | How today's site is built; where the site design is going |
| docs/SUPPLY-CLOSET-PLAN.md | The Supply Closet shelves, Break Box included |
| docs/WORKSHEETS-PLAN.md, docs/LIBRARY-PLAN.md, docs/GAMES.md | Worksheets; the Reading Room; Recess |
| docs/ECOSYSTEM.md | How the shelves hang together |
| docs/CURIOSITIES.md, docs/LESSON-PLANS.md | Curiosities (the second shape); tool lesson plans |
| docs/TOOL-CONTRACT.md | What every tool must do, and the Polish checklist |
| docs/KIT.md, docs/families/, docs/ART.md | The shared kit, family engines, the art pipeline |
| data/instruments.csv, scripts/instruments.py | The instrument list (what a day may name as a tool), demand and gaps |
| docs/BUILD-PLAN.md, docs/TOOL-BINS.md | Old tool build waves and bins: the catalog, now a parts bin (DESK-ANSWERS 2026-12-09) |
| docs/agents/*.md | Briefs for each agent role (SPEC, BUILD, REFINE, CODEX-*, DAY-WRITER and others) |
| docs/CONSOLIDATION-PLAN.md, docs/GREEN-PLAN.md | Records: the consolidation (its open step 5 items are later.csv L131) and the green plan (read stamps replaced it) |
| data/plans/course-list.csv | The 120 courses: id (the frame slug), subject, grade, core, term, status (data/plans/README.md) |
| data/plans/math-4/, docs/courses/math-4/ | The grade 4 math pilot, kept blind, reconciled under later.csv L13; not a course id |

## Standing facts

- 120 courses (118 active, 2 world languages shelved; the list is data/plans/course-list.csv); 58 in the four core subjects (52 flagged core plus 6
  electives), and 8 health and PE courses flagged core, so 60 flagged core in all. World languages stay in the course counts as a reminder. Every course is finished to the adoption bar;
  never call that unrealistic.
- The blind rule: writers and first readers never open a subject's earlier planning (each brief lists the paths),
  so old work cannot steer the new layers; a reconcile step then settles each difference by a named source
  (PRODUCTION-PATH step 1).
- There are no outside human readers: the expert, Codex, sensitivity, safety and answer-key agents take those
  places (settled 2026-11-14, see DESK-ANSWERS). Nothing here has been tried with a student or read by a working
  teacher, and the source search, the bar drafts and the standards check rest on agent reports.
- Codex runs by script, with no clicks: the read runner night_reads.py (docs/pipeline/shared/curriculum/codex-night/), the lanes
  (codex_lane.py, section_run.py). Usage runs out at times; every runner stops softly and resumes where it left off.
- Questions for Cory go on the Review Desk (address in docs/agents/RUNBOOK.md) as question cards with a pick, and
  are said in chat too. A card's status goes from `question` to `answered`; Cory answers in a comment. Sara's
  session cannot open the Desk, so the main session places her cards. Cory wants pushback and welcomes questions
  about earlier decisions.
- After changes, refresh the Desk: `python -X utf8 scripts/course_status.py <out.json>` (doc `stats/courses`) and
  `python -X utf8 scripts/plan_flow.py <out.json>` (docs `stats/plan-c0`, `plan-c1`, ... from <out.json>.parts/, sent together in one ArtifactData batch; the Desk joins them, so the plan has no size cap; node states in data/plans/flow-status.csv).
  Then refresh the signed-out copy: ArtifactData `list` on `items` (limit 1000) and `stats` (limit 100) with out_dir
  `<dir>`, run `python -X utf8 scripts/desk_snap.py <dir> <folder holding desk.html>`, and republish the Desk page
  with `files: {"snap.json": "<that folder>/snap.json"}`. Viewers who are not signed in see only this copy (no
  comments, no live updates), so skipping it leaves the shared link showing old data.
  When a review step closes, add its result to data/plans/flow-results.csv (node, then two or three sentences:
  findings per reader, main fixes, what went to Cory).
- Parked work gets a row in data/plans/later.csv; mark a row done rather than deleting it, and act on any row whose
  trigger has passed.
- Stale notes are expected often. A note that waits on other work starts `Pending(<file>, <file>#<text> or <plan
  node>):`; `python -X utf8 scripts/stale.py check [files]` fails a marker whose work has landed. When a layer
  lands, run it and rewrite what it flags.
