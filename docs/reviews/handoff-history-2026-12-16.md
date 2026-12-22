# Handoff history: the state as of 2026-12-16 (replaced 2026-12-21)

Where the work stands and what to do next, as of 2026-12-16 (every frame and scope green; unit plans green in every
active subject but the newest Arts and Music grades; every written core day retrofitted to the lesson day engines
(kit 20); every Codex lane closed on 2026-12-16 at 11:20 MST with 1 percent of the pool left; math grade 1 unit 8
written by the math lane). A new session starts at "How to start" below. The reasons behind
decisions are in the decision log,
[agents/decisions/DESK-ANSWERS.md](agents/decisions/DESK-ANSWERS.md). If another page disagrees with this one, find
which is stale, fix it and say so.

Where every kind of file lives and who writes it: [../data/homes.csv](../data/homes.csv) (`scripts/homes.py kind <path>`). How to make a change that reaches past one day: [CHANGES.md](CHANGES.md).

## State now (re-baselined 2026-12-12; continuity sweep of the planning docs)

The older dated entries are in [reviews/handoff-history-2026-12-02.md](reviews/handoff-history-2026-12-02.md) and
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
  scheduled task and one worktree per lane. Two runs so far. The waterfall (2026-12-11 to 12) wrote sections and
  core days and stopped with 15 percent saved. The retrofit run (2026-12-15, pool reset early) first retrofitted
  every written core day to kit 20 (one `retro-<subject>[-n]` lane per course; done on main about 07:00 MST), then
  worked forward: science 6 and social studies 5 (gate R2), a proof unit in each of the seven non-core subjects
  (all read and merged), health K to 2 units 1 and 2 landed. Lemay stopped every lane but math at 22:35 MST on
  2026-12-15 with about 2 percent of the pool left; the math lane was to write math grade 1 unit 8 down to a 1 percent
  floor. It wrote unit 8's section plans (PR #1668) and then stopped at its DATA job (`math-grade-1:054:stopped`:
  the job would not change existing unit 8 rows). The lead marked it done on 2026-12-16 at 06:52 MST (unit 8's
  data already existed from PR #1322) and restarted the lane: DAY 8.1 to 8.3 (job 055) and the unit 8 key (job 057) merged in PR #1673;
  the lane then soft-stopped at 1 percent before 062 (course check key, unit C) and 064 (retool close). On
  2026-12-16 at 11:20 MST, on Lemay's word, every lane task (40 Curio* tasks, math too) was disabled, runners killed,
  the old `_work\lanes\sd-*-old` worktrees removed (untracked files and old job logs saved in
  `_scratch\lanes-old-saved-20261216\`), and each lane's last job and wait written to
  `_scratch\sd-lanes\END-STATE-20261216.md` on the PC (copy: pipeline/shared/pc-sd-lanes/). A stray copy,
  `_work\lanes\sd-health-buildcopy` (not a worktree, from 2026-12-14), is still on the PC: delete it once checked.
  Pool resets 2026-12-21 19:19 MST; PC user env
  CURIO_SOFT_FLOOR=1. For unit 8's reads: days 158 and 159 have 21 solo minutes, not 25; day 160 has a 5-minute exit,
  not the planned 15-minute exit and response; retrieval is blank on 159 and 160; E151 reuses day 2's dot case.
  Runner gap: after the lead clears a `:stopped` wait the lane exits instead of going on (restart it). All 40 lane tasks are disabled with their setups saved; they restart only
  on purpose (COURSE-RUN.md, "The lanes"). Their open lane pull requests (#1410, #1415, #1423, #1435, #1531, #1566,
  #1580, #1581, #1652) hold work that still fails the gate or the chain lock: each is finished and merged, or
  closed, when its lane runs again. The next pool opens 2026-12-21 at 19:19 MST. Cost per piece:
  [reviews/](reviews/), [pipeline/LANE-NOTES.md](pipeline/LANE-NOTES.md) and the post-session review
  ([pipeline/shared/plan-docs/](pipeline/shared/plan-docs/2026-12-12-codex-6-3-post-session-review.md)).
- **The lesson day shape and engines** (Lemay, 2026-12-14; docs/courses/ENGINES.md, LESSON-DAY.md "The day
  shape"): a day is blocks (ELA K to 5 runs two); each block runs an engine (math `explicit`: Warm-up, Teach,
  Together, On your own, Partners, Exit ticket; 17 more, among them ELA 3 to 5 `skills`); every part name starts with
  a role word; four invariants per block (Warm-up, a `Show:` line, a solo floor, an Exit ticket). scripts/dayshape.py
  v2 reports it (`report --triage`, `shape --course`). KIT-VERSION 20. Gates (ENGINES.md, "Reassessment gates"): R1
  passed 2026-12-15; R3 passed and the retrofit ran; R2 passed for science and social studies (data/lanes/cleared.txt),
  not yet for math and ELA; every non-core subject's proof unit passed (`proof:<lane>`), which lifts its day hold; R4
  (the grade 2 teacher's review and one full grade) is open. Science K to 3's 328 days were retrofitted, final-read and
  re-signed off on 2026-12-16 (PR #1670, Lemay's pre-approval). ELA 3 to 5 Skills content is built and read for grades 3 and 4 (`skills:<course>`);
  grade 5 is next.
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
- **Math grade 1** (PR #1322, 2026-12-16): days 1 to 150 on main in the kit 20 day form, written and partly read by
  Claude; the math lane wrote unit 8 (sections, days 151 to 160, unit 8 key; PRs #1668, #1673); the course check key (062) and
  retool close (064) are still queued. Not yet final-read: sections 6.5 and 7.1
  to 7.4, days 147 to 150; key reads pass for unit 1 only (units 2 to 4 fixed, waiting for a blind reread).
- **Math grade 2 unit 1** (draft PR #1324): 19 days in the day shape, written for a grade 2 teacher's review (the
  review that started the day shape, 2026-12-13). Her second look waits on the owner; then a fix pass, the key loop
  and a final read. Packets: docs/pipeline/shared/curriculum/math-grade-2-unit-1-review/.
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
- **The site**: live but not marketed (marketing starts when all curriculum is written and at least 75 percent of the instruments the written days name are built; Cory 2026-11-24, denominator restated 2026-12-13). scripts/course_pages.py builds hidden course and unit pages for all 52 core courses
  (`SHOWN = False`); the design is [SITE-DESIGN.md](SITE-DESIGN.md). Day pages will be one source file per day,
  published as one page per section with each day as an anchor (settled 2026-11-15, see DESK-ANSWERS).
- **Tools** (rebuilt around demand, Lemay 2026-12-09; ROADMAP Track 1): the old catalog is a parts bin, never a
  queue. data/instruments.csv (129 instruments, scripts/instruments.py) is what days and plans may name; the gate's
  `instruments` step binds, and a writer brings in a new tool with one row in data/plans/<course>/tool-asks.csv. The
  demand table and the held "asks may be missing" units are data/plans/instrument-demand.csv and instrument-gaps.csv.
  Recess games are active (Lemay, 2026-12-02) and take outside work through `outside-ok` issues. Live tools stay live
  and claim no course coverage (BASELINE rule 26).

By course: [COURSES-STATUS.md](COURSES-STATUS.md) (generated; never edit by hand). By step: the Desk Dashboard's
plan flow, drawn as the seven stages of [COURSE-RUN.md](COURSE-RUN.md) for all 118 active courses (core bright,
core electives and other subjects faint), node states in data/plans/flow-status.csv. Parked work: data/plans/later.csv.

## Next steps, in order

Every course runs by [COURSE-RUN.md](COURSE-RUN.md); work goes serially up through the grades.

1. **Until the pool resets (2026-12-21, 19:19 MST), Claude in the cloud or on the PC:** every non-arts progression,
   frame, scope and unit plan is green (math grade 1's scope delta read passed, PR #1672). Next:
   the math grade 1 reads left (sections 7.1 to 8.3 and days 126 to 160 have no
   read on file; these are also math's R2 evidence); ELA grade 5 Skills content; any node a lane run turns "changed" (live list on
   curioclass.org/ops; recipe in [pipeline/FINAL-READS.md](pipeline/FINAL-READS.md), "Lane runs and re-greens").
   Known leftovers:
   - ELA R2: grade 4 unit 2's reads all pass on branch `claude/ela4-r2` (lane/ela now points at it; days 74 to 77 and 80
     read 2026-12-17 on the PC, day 77 got exit s02-X77, day 80 exit sC-X80-source; days 78 and 79 are not written yet).
     Its new items s02-X77, s02-P77-spell1/2 and sC-X80-source and the changed sC-P80-story still need a blind key read;
     day 81 must hand back sC-X80-source. lane/ela cannot land yet: its unit 1 DATA jobs added skills rows that days 1 to 38 never use
     (ELA 4 gate lines 205 to 301), and unit 1's days need rewriting in the engine shape.
   - ELD K to 2: the final reads' RIPPLE means sections u03-1, u04-1, u06-1, u10-1, u12-1 and u14-1 and their check
     days must follow the three-day talk-task schedule; days.csv check days 157, 203, 242, 292, 336, 449 and 477 miss
     carried talk codes. The ELD lane committed 22 unfinished `.md.tmp` read reports under
     docs/reviews/english-language-development-grades-k-to-2/: finish or remove them at its next run.
   - PE and health K to 2 now use the kit's marks ("shown, shown with help, not yet seen") from the frame down to the
     unit plans; some sections and days still say "met, partly": align them at their next edit. PE days.csv day 229
     names three water rules health unit 13 lacks. PE unit plans 2 to 4 day tables are stale (`plan.py tables`).
   - SEL K to 2 unit 3's error register skips K, which section 3.2 uses (later.csv L205; 3.2 itself green, PR #1681).
     Library grade 1 job 021: the draw passes after the u03 directions stopped reading the answer titles aloud; the
     wait is marked done, so the lane takes it up at its restart. Environmental Science unit 5's sensitivity read is
     applied (L68, PR #1682); its days get the same read when written (L206).
   - Recipes and briefs: docs/pipeline/shared/curriculum/retrofit-reads/ and .../regreen-reads/ ([pipeline/shared/](pipeline/shared/)).
   - Lane costs and PC gotchas: [pipeline/LANE-NOTES.md](pipeline/LANE-NOTES.md).
2. **Owner calls waiting:** the R2 go for math
   and ELA; the grade 2 teacher's second look (R4).
3. **At the reset, on purpose:** restart the lanes the owner names (COURSE-RUN.md, "The lanes"): each worktree
   merges main first; the soft floor is the PC's `CURIO_SOFT_FLOOR` (1 since 2026-12-15). Then finish or close the
   nine open lane pull requests. Lanes write forward under kit 20: core days up the grades behind R2, non-core
   sections and days from their proof units.
4. **Key reads after days** (kit 18): a Codex contributor key read per unit, then Claude's key loop (COURSE-RUN.md
   stage 5) turns the unit green.
5. **Science K to 3 to live:** every node read and stamped green (done with PR #1670), picture art made and checked,
   then the owner's word to add them to course_pages.SHOWN_COURSES. Live course pages stay noindex until all
   curriculum is written.
6. **Tools, steps 2 to 5 of Track 1:** once every unit plan of every subject is written and green (only the newest
   arts grades remain), and on Lemay's go: one brief per instrument, then the parts bin, then one proven tool per
   class. Until then new tools come in by a tool-asks.csv row whenever a plan needs one (Desk cards q-tools-1 to 3).
7. **Before any course goes live:** the watch items in later.csv L101 and the course's stage 7 finish.

## How to start

Read [AGENTS.md](../AGENTS.md), then COURSE-RUN.md (PRODUCTION-PATH.md for background), [GLOSSARY.md](GLOSSARY.md), the decision log and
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

Each rule lives in one doc. Dated reports go in docs/reviews/; retired docs are in S:\CurioClass-archive (INDEX.csv).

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
| docs/COURSES-STATUS.md, docs/BUILD-BOARD.md | Generated status (course_status.py, board.py); never edit by hand |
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
| docs/CONSOLIDATION-PLAN.md | The consolidation, steps 0 to 6 (reports in docs/reviews/consolidation/) |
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
