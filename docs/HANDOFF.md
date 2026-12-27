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

Lemay, 2026-12-22: Claude only, on the new models. Codex lanes stayed off until 2026-12-25.
The Codex push is running since 2026-12-25, 18:40 MST, uncapped on Lemay's word:
[pipeline/shared/plan-docs/2026-12-25-codex-push-plan.md](pipeline/shared/plan-docs/2026-12-25-codex-push-plan.md).

| Job | Model |
|---|---|
| Writing days | Opus 5.6 (Sonnet was tested and makes about twice the hard faults) |
| Fixes from a reader's exact list, table and data edits | Sonnet 5.6 |
| Cold final reads, unit plans, sensitive history, hard calls | Opus 5.6 |
| Copying, filing, simple checks | Haiku 5.5, or a script |
| A second opinion on a big design choice | Fable 5.2, sparingly |

The final reader is never the writer.

**Restart here (2026-12-24, afternoon).** Every unit plan in the active subjects has a passed final read, math 5 unit 8
last; what is left is American Sign Language and Spanish, shelved. All grade closes are done except grades still being
written. No thread is running. Every finished piece is landed or in PRs #1945, #1946 and the records PR after them.

| Course | Written and read | Next |
|---|---|---|
| Math 5 | days 1 to 109 | day 110 |
| ELA 6 | all 160 days, closed | ELA 7, texts chosen, no days yet |
| Science 8 | units 1 to 4 on main; section 5.1 (days 105 to 110) on lead/land-next12 | day 111; unit 5 lands whole |
| World History I | units 1 to 3 (days 1 to 46) | unit 4, day 47 |
| US History I | unit 5 only (days 72 to 92) | units 1 to 4 (days 1 to 71), then unit 6 |

- **Now:** the Codex push (link above). Claude reads beside it until its pool is at 92 percent.
- **Still closed until Lemay's word:** tool building (needs an approved design), public course release, anything sent or spent.
- **Parked work:** data/plans/later.csv, newest rows L272 to L300.
- **Before a landing** also run `scripts/print_check.py` on the changed pages and the gate's shared checks.

**Earlier: the night of 2026-12-22 (written 2026-12-23, 02:13 MST).** Where this differs from the block above, that one wins. The night run stopped on purpose near the end of the weekly pool. The
pool resets 2026-12-29 at 13:00 MST, or when Lemay uses the manual reset. In the morning, in order:

1. Look at the open pull requests and at main's last gate and deploy. The night's last content
   train (PR #1896) and the records (PR #1897) landed at 02:55; one small records pull request followed.
   Main's own gate now reuses the pull request's run (`scripts/gate_reuse.py`, PR #1895),
   so main is ready in about 6 minutes.
2. Read "Restart here" at the top of each `S:/CurioClass/_scratch/push-2026-12-22/state/<stream>.md`, run `git status` in
   each worktree, and reread anything half-written before building on it.
3. Start the streams again: finish started units and their keys before a new unit.

**What passed:** answer keys went from 74 of 225 written units with a current pass to 243 of 255, with none failing. The
eight never read are the old grade 4 math pilot (`math-4`, seven) and ELA 6 unit 2; US History I unit 5, World History I
unit 3 and ELA 11 unit 1 are part-written; math grade 2 unit 1 changed and is held. The course check days have 3 unread
questions left (library kindergarten and grade 1). Landed and signed: World Geography I units 1 to 11, library grade 2,
theater 1 to 15, visual arts 1 to 15.
**What is open:** data/plans/later.csv, L244 to L269. First jobs: ELA 6 unit 2 (L258) and science 8 unit 1 (L257), both
part-written and landing only when whole; math 4's lighter marking needs a new reader (L244); two social studies 5 exit
pages do not print (L260); arts plans left are theater 16 to 20 and visual arts 19 (L263). Math grade 2 unit 1 waits
for the teacher reader (L213).

**ELA 6 unit 2 lives on `lead/ela6-unit2`:** its pages are already back there, so do not run the revert of `7b119058b` again.
A plain merge of the older branches leaves the pages out (L258).

**Dashboard:** 19.8% of all pieces done before the push, 25.05% after it (`dashtally.py` in the push folder counts it).

The work is split into ten sessions; who owns what, and the rules they share, are in
[pipeline/shared/plan-docs/2026-12-22-push-streams.md](pipeline/shared/plan-docs/2026-12-22-push-streams.md).

**A unit's key pass does not cover course check days** (found 2026-12-22, later.csv L238): `keyread.py count` lists their
unread questions, about 1,250 of 1,720. Read them with `keyread.py pack <course> C` before calling a course done.

**Answer keys come before new units** (Lemay, 2026-12-22). On 2026-12-22 only 74 of 225 written units had a current key pass
(65 failed, 43 incomplete, 35 never read, 8 changed). Each stream finishes the units it has started, then clears its keys;
the arts unit plans go on. The live count: `python -X utf8 scripts/keyread.py count`.

Nothing in tools is built, removed or reshaped until every unit plan is written and Lemay approves a design
(Lemay, 2026-12-22).

## Left from the morning of 2026-12-22

The early jobs (J1, J4, J5, D1, PRs 1881 and 1882) all landed. What was left over is listed here:

Nothing is left outside the list: every open point is a row in data/plans/later.csv. Work kept off main on purpose:
`lead/side-reads-15` (ELA 6 unit 2, signed through day 43), `lead/push-checks-ela-44` and `lead/ela6-unit2` (all of it),
`hold/eld-3-to-5-uncut-2026-12-22` (L267), `hold/ela-uncut` and `hold/math-uncut` (L223),
and `claude/lane-runner-reads` (L265). The 11 `lane/*` branches are on the owner's PC only: GitHub
deleted each one when its last pull request merged, and their content is on main.

The tools study is in [pipeline/shared/tools-study-2026-12/STUDY.md](pipeline/shared/tools-study-2026-12/STUDY.md).

## State now (re-baselined 2026-12-21, after the burn)

The 2026-12-16 state is [reviews/handoff-history-2026-12-16.md](reviews/handoff-history-2026-12-16.md); older dated entries are in [reviews/handoff-history-2026-12-02.md](reviews/handoff-history-2026-12-02.md) and
[reviews/handoff-history-2026-12-01.md](reviews/handoff-history-2026-12-01.md); the 2026-12-04 state is in git.

- **How work lands.** Nothing pushes to main. Units are claimed with a `unit/<course>-uNN` branch, lanes push
  `lane/<subject>` and `lane/sections-<subject>`, other lead work goes on `lead/<topic>` or a session's `claude/`
  branch, outside work on `outside/<issue>-<name>`; each merges by pull request once its `gate` check shows 0 new
  failures (AGENTS.md, "Who commits"). Open pull requests with auto-merge on; the gate takes about 25 minutes. Lane
  branches open none: the lead checks the finished lanes and merges them together about every three hours
  (`scripts/lane_batch.py build`; Lemay, 2026-12-26). The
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
  [reviews/arts-final-reads-open-items-2026-12-17.md](reviews/arts-final-reads-open-items-2026-12-17.md). Keep arts out of Codex queues.
  Section plans and days (2026-12-24) run the same way: open `S:\CurioClass\_work\gemini-arts` and say "please catch up to
  main and list open issues". Visual arts K to 2 is first (#176, then #177); the brief is
  [pipeline/briefs/gemini-arts.md](pipeline/briefs/gemini-arts.md), filled by `scripts/kit.py`. Not started yet. The other chain subjects build from the generic kit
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
- **Math grade 2** closed 2026-12-23 (PRs 1925 and 1927): unit 1 carries the grade 2 teacher reader's notes, and a
  fresh ten-day sample found no serious fault. Draft PR 1324 is replaced by these and closed.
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

1. **Now:** the push at the top of this page.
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
