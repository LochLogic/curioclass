# Handoff history: the page as it stood on 2026-12-31 (a record, nothing here is current)

Where the work stands and what to do next, as of 2026-12-31 (late afternoon, work paused). A
new session starts at "How to start" below. The reasons behind decisions are in the decision log,
[agents/decisions/DESK-ANSWERS.md](../agents/decisions/DESK-ANSWERS.md). If another page disagrees with this one, find
which is stale, fix it and say so. The page this one replaced is
[reviews/handoff-history-2026-12-30.md](handoff-history-2026-12-30.md); nothing in it is current.

Where every kind of file lives and who writes it: [../data/homes.csv](../../data/homes.csv) (`scripts/homes.py kind <path>`).
How to make a change that reaches past one day: [CHANGES.md](../CHANGES.md). How to close out a long stretch of work and
bring this page up to date: [RESET-CHECKLIST.md](../RESET-CHECKLIST.md).

## Restart here (2026-12-31)

**The writing lanes are paused until the Codex reset, 2026-12-31 at 18:00 MST (17:00 Pacific; Lemay).** A new session runs the
push; its step by step is [pipeline/shared/lead-tools/RUN-CARD.md](../pipeline/shared/lead-tools/RUN-CARD.md). Nothing
starts by itself: every lane has a STOP file, its work is committed, and it already holds the lead's signed copies.
When the pool is back: `bash /s/CurioClass/_scratch/lane-restart.sh <lane>...`, **core subjects only** (math, ELA,
science, social studies) for the whole run (Lemay, 2026-12-31). The other subjects' lanes stay stopped.

**Every finished course passed its final check on 2026-12-30.** Science 8, Health K to 2, PE K to 2, computer science 2 and 3, career 9 to 12, and
library 3 and 4 had failed on 2026-12-25; each was repaired and passed two new readers. Library 2 passed its first one.
SEL 3 to 5 plans 1.1 to 2.1 are signed. SEL 3 to 5 plan 2.2 needs the same rebuild as 2.1 before any lessons.
All of it is published (2026-12-31, 07:37).

**Written so far:** 6,384 of 17,047 lessons (37 percent); 4,952 of them in the four core subjects. 42 courses are fully
written and read by lesson. Live counts are on
curioclass.org/ops, not here.

| Part written | Lessons | Next |
|---|---|---|
| ELD K to 2 | 400 of 480 | days 401 and 403, then units 18 to 20 |
| SEL K to 2 | 147 of 192 | sections 15.1 to 15.3, written on lane/sel and in repair |
| Biology | 139 of 160 | day 139 (the unit 9 check), then unit 10 |
| World History I | 133 of 160 | the unwritten days 126, 128, 134 and 136, then reads of sections 9.1 to 9.3 whole |
| Math 6 | 141 of 160 | days 142 and 143 (the unit 7 check), then unit 8; unit 7 opens math 7 section 2.4 and math 8 |
| US History I | 121 of 160 | day 108, then unit 8 |
| Civics | 95 of 160 | days 96 and 97 (the unit 6 check), then unit 7 |
| World Geography II | 85 of 160 | day 85 (the unit 7 check), then unit 8 |
| ELA 7 | 81 of 160 | days 82 and 83 (section 3.6 and the unit 3 check), then unit 4 |
| World History II | 67 of 160 | section 5.4 (day 68 on) |
| Chemistry | 31 of 160 | unit 3 |
| Math 7, PE 3 to 5, library 5 | 25 of 160, 22 of 240, 27 of 30 | 2.4 (its gate is open since 2026-12-30: after the lane restarts, run `codex_lane.py done math math-grade-7:023b:gate` there); 2.1 second look; days 28 to 30 |
| ELD 3 to 5 | 21 days | section 1.1 is written; day 22 opens unit 2 and hands back X21 |
| Computer science 4, health 3 to 5 | 18 of 32, 4 of 90 | section 4.1; section 2.1 |
| Algebra II, ELA 11 | 5 each | probe sections only; they wait for earlier courses |

**Answer keys:** of the written units nearly all have a passed blind read and none has failed; the rest are still being
written or read, changed since their read, or in the grade 4 math pilot. `python -X utf8 scripts/keyread.py count` gives the live list, course check questions included.

**Whole-plan reads (one cold read of a finished course's plans):** PE K to 2, library 4, career 9 to 12 and computer
science 2 and 3 passed on 2026-12-29. The other finished courses have
none yet.

**Lanes waiting for another course** (their ledger gate stays shut until the words and skills they need are taught):
math 8, algebra I, geometry, algebra II, physics, earth and space science, ELA 8, 9 and 10. Never loosen a gate to open
one. ELA 8 also waits for ELA 7 unit 1's ledger rows to be confirmed lesson by lesson.

**Still closed until Lemay's word:** tool building (needs an approved design), public course release, anything sent or
spent, account settings.

**When the push ends:** make the reading-load check of later.csv L302; close out with
[RESET-CHECKLIST.md](../RESET-CHECKLIST.md).

## How the work runs now

- **How work lands.** Nothing pushes to main. Lanes push `lane/<name>` and open no pull requests; the lead merges
  finished sections into one combined pull request about every three hours (Lemay, 2026-12-26), with auto-merge on.
  Other lead work goes on `lead/<topic>`, outside work on `outside/<issue>-<name>`. Each merges when its `gate` check
  shows 0 new failures; a full batch takes about an hour, so keep one under about 500 changed lesson pages. A course
  chain subject with an unsigned section in the batch is held out whole. Every passing push to main deploys; no course
  is shown yet (`course_pages.SHOWN_COURSES` is empty).
- **The path of a section** (COURSE-RUN.md, "The lanes"): Codex writes it; Codex reads it with several narrow readers and
  fixes it, up to three rounds, then makes one last fix; Claude gives the final read and fixes what is left; the answer
  keys get a blind read by a reader who has not seen the pages. Nothing is final without Claude's read. Faults that keep
  coming back go into [pipeline/kit/lessons.txt](../pipeline/kit/lessons.txt), which every lane reads. If fewer than half of
  a lane's first four sections pass the final read, that lane stops until its instructions are mended.
- **Lanes do not read course check days**, so the lead gives each of those its first read.
- **Marking** (Lemay, 2026-12-28): keep the student work; teachers mark only the key questions closely, sort or
  spot-check the rest, spread it over named days, and the page prints honest minutes. End-of-unit questions are marked in
  full. Older heavy days: later.csv L317.
- **Green means read, and only Claude turns a layer green** (AGENTS.md, "Reads and stamps";
  [pipeline/FINAL-READS.md](../pipeline/FINAL-READS.md)). Core courses need a filed contributor read; course chain subjects
  need Claude's final signature, which works only from `S:\CurioClass\_work\claude`.
- **An answer given away is a hard fault** only when the child can copy the answer to that same question or was just told
  it. Passed lessons are not reopened for this rule.
- **Outside Arts and Music, every progression, frame, scope and unit plan of every active course is written and read.**
  World languages stay shelved. Every subject outside math, science, ELA and social studies runs as a course chain with issues made one layer
  at a time (AGENTS.md, "Course chain").
- **Arts and Music was rebuilt from the top** (Lemay, 2026-12-29): 51 courses replace the 20 band courses. K to 5 is
  music and visual art, 64 lessons a year, with two optional drama and dance sets; grades 6 to 8 have 15 studios; high
  school has 22 courses. The program and its rules: [courses/arts/PROGRAM.md](../courses/arts/PROGRAM.md). The progressions
  and all 51 frames are written and read, and so are the 14 K to 5 scopes (2026-12-30; open items in later.csv L332).
  Next: grades 6 to 12 scopes and the first K to 5 unit plan; the owner sees
  the first unit plan before any lesson is written. The lead writes them for now; the Gemini helper has no arts work until an issue is labeled for it. Keep arts out of Codex queues.
- **Old arts plans are scrap** (Lemay, 2026-12-29): kept whole on the git branch
  `archive/arts-20-courses-2026-12-29`, off the live path. Nothing in them counts as done, and anything reused is new
  text that needs a complete new read in its new course.
- **Lane mechanics:** `scripts/codex_lane.py` on the owner's PC, one scheduled task (`CurioSD-<lane>`) and one worktree
  (`_work\lanes\sd-<lane>`) per lane. A STOP file in `build\lanes\<subject>\` ends a lane after its job. Costs and PC
  gotchas: [pipeline/LANE-NOTES.md](../pipeline/LANE-NOTES.md).
- **The lesson day shape:** docs/courses/ENGINES.md and LESSON-DAY.md; `scripts/dayshape.py` reports it.
- **Owner calls are delegated** (2026-12-02): Claude decides triage calls, rigor first, then the cheaper option; only
  foundational ones (course structure, what a course is for, policy) go to Lemay.
- **Soft reference year:** docs/courses/CALENDAR.md is the shared 160-day grid; `scripts/school_year.py` reports, never
  gates.
- **Work board:** curioclass.org/ops, rebuilt from main on every push (.github/workflows/ops.yml).
- **The site** is live but not marketed; science K to 3 goes live first, after its picture art (L211) and Lemay's word,
  and the watch items in later.csv L101.
- **Funding outreach** is active and the owner sends everything. Funding files stay out of this public repository.

## Next steps, in order

1. **The core run:** the core courses in the table above, lowest grade first where there is a choice. What unwritten days must
   hand back, and the points final readers left: [reviews/owed-notes-2026-12-31.md](owed-notes-2026-12-31.md).
2. **At the end of the push:** the closeout above, then one result page: lessons written, faults per lesson, what the
   push cost.
3. **Finish the nearly finished side courses** (after the core run, on Lemay's word): SEL and ELD K to 2, library 5, then their
   whole-plan reads and course finishes (COURSE-RUN.md, stage 7).
4. **Up through the grades,** lowest first: math 6 and 7, ELA 7, then the high school courses as their gates open.
5. **Whole-plan reads** for the other finished courses.
6. **Tools:** the study is in [pipeline/shared/tools-study-2026-12/STUDY.md](../pipeline/shared/tools-study-2026-12/STUDY.md);
   its design question is on the Desk and nothing is built until it is answered.
7. **Before any course goes live:** later.csv L101 and the course's stage 7 finish.

Parked work: data/plans/later.csv, open rows. By course: [COURSES-STATUS.md](../COURSES-STATUS.md) (generated).

## How to start

Read [AGENTS.md](../../AGENTS.md), then COURSE-RUN.md, [GLOSSARY.md](../GLOSSARY.md), the decision log and
[BASELINE.md](../agents/decisions/BASELINE.md). The pipeline guide is [pipeline/README.md](../pipeline/README.md).
Everything a session needs lives in this repository: briefs, filing scripts, job packets, runners and markdown
snapshots of the plan docs are in [pipeline/shared/](../pipeline/shared/README.md) (moved from the cloud project's files
on 2026-12-17). Put new ones there, never only in a project folder or a chat. Lane costs and PC gotchas:
[pipeline/LANE-NOTES.md](../pipeline/LANE-NOTES.md).

The folders (the truth is the GitHub repository, branch `main`):

| Folder | Branch | Who works there |
|---|---|---|
| `S:\CurioClass` | `main` | The owner's PC checkout : the Codex readers read it, so it stays on main and is never edited while they run |
| `S:\CurioClass\_work\` | none (git-ignored) | The PC's working files: lane worktrees (`_work\lanes\`), the job Python (`_work\tools\`). Moved here on 2026-12-12 from `S:\CurioClass-lanes` and `S:\CurioClass-tools`; an older note may still name those. Lane runbook: docs/pipeline/shared/pc-sd-lanes/README.md |
| `S:\CurioClass-sources` | none | Base texts and references (AGENTS.md); stays where it is |
| `S:\CurioClass-archive` | none | Set-aside files; anything needing deletion moves to `<what>-<date>\` here |

Work is committed on a `unit/`, `lane/` or `lead/` branch and reaches main only by pull request (AGENTS.md). Cloud
sessions work in their own clone; lanes on the PC use their own clone roots. Commit only your own files.

## Doc map: which doc owns what

Each rule lives in one doc. Dated reports go in docs/reviews/. Retired docs leave the repository for S:\CurioClass-archive
(INDEX.csv); docs/archive/ holds only the old roadmap histories. A doc kept for its links but no longer followed
carries a "Record" banner at its top (2026-12-21: BUILD-PLAN, BUILD-BOARD, CONSOLIDATION-PLAN, GREEN-PLAN,
PRODUCTION-PATH and the pre-lane pipeline notes; BUILD-BOARD and PRODUCTION-PATH had theirs added 2026-12-29).

| Doc | Owns |
|---|---|
| AGENTS.md | Rules for every worker: commits, turns, the folders, house style |
| docs/HANDOFF.md | Current state, next steps, standing facts, this map |
| docs/VISION.md | The north star, the pillars, how the site talks, what we will not do |
| docs/FOUNDATION.md | Purpose, who it is for, the promises, the bar, how work is checked |
| docs/ROADMAP.md | The one plan: tracks and their status |
| docs/RESET-CHECKLIST.md | Closing out a long stretch of work: what to publish, check, update and clear |
| docs/PRODUCTION-PATH.md | Why the core was planned top down, layer by layer (a record; COURSE-RUN.md is how courses run now) |
| docs/COURSE-RUN.md, docs/pipeline/ | Running a course through the pipeline; the pipeline kit and guide |
| docs/APPROACH.md, APPROACH-MATH/ELA.md | How Curio Class teaches; which standards and why; per-subject approach |
| docs/RESEARCH-BASIS.md | The research behind the design, as a paper; published in the Front Office (/front-office/research/) |
| docs/APPROACH-SOURCES.md | The sources behind the approach and their access notes |
| docs/ADOPTION-BAR.md, ADOPTION-BAR-SUBJECTS.md | The adoption bar and each subject's standing against it |
| docs/RUBRIC-*.md | The rubrics the reads score against |
| docs/GLOSSARY.md | Our words for our things |
| docs/agents/decisions/BASELINE.md, DESK-ANSWERS.md | Lemay's standing calls; the append-only decision log |
| docs/COURSES-STATUS.md | Generated course status (course_status.py); never edit by hand |
| docs/BUILD-BOARD.md | Generated board of the retired tool waves (board.py): a record until tool work resumes |
| docs/SITE.md, docs/SITE-DESIGN.md | How today's site is built; where the site design is going |
| docs/TEST-PREP-PLAN.md | The test prep idea (GED, ACT, SAT and others), saved for later |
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
| data/plans/course-list.csv | The 151 courses: id (the frame slug), subject, grade, core, term, status (data/plans/README.md) |
| data/plans/math-4/, docs/courses/math-4/ | The grade 4 math pilot, kept blind, not a course id |

## Standing facts

- **Work kept off main on purpose:** `hold/eld-3-to-5-uncut-2026-12-22` (later.csv L267), `hold/ela-uncut-2026-12-21` and
  `hold/math-uncut-2026-12-21` (L223), and `lane/statistics` (days 1 to 17, a one-time size test, L319).
- **A subject held out of a combined pull request** is restored from the lead's own copy after main is merged back, or its
  signed work is lost. Main reaches the lanes only through the lead branch.
- **After a question is added to a day in a closed grade,** renew that day's mark.

- 120 rows in data/plans/course-list.csv: 117 active courses, 2 world languages shelved, 1 folded into Economics; 58 in the four core subjects (52 flagged core plus 6
  electives), and 8 health and PE courses flagged core, so 60 flagged core in all. World languages stay in the course counts as a reminder. Every course is finished to the adoption bar;
  never call that unrealistic.
- The blind rule: writers and first readers never open a subject's earlier planning (each brief lists the paths),
  so old work cannot steer the new layers; a reconcile step then settles each difference by a named source
  (PRODUCTION-PATH step 1).
- There are no outside human readers: the expert, Codex, sensitivity, safety and answer-key agents take those
  places (settled 2026-11-14, see DESK-ANSWERS). Nothing here has been tried with a student or read by a working
  teacher, and the source search, the bar drafts and the standards check rest on agent reports.
- Codex runs by script, with no clicks: the read runner night_reads.py (docs/pipeline/shared/curriculum/codex-night/), the lanes
  (codex_lane.py). Usage runs out at times; every runner stops softly and resumes where it left off.
- Questions for Lemay go on the Review Desk (address in docs/agents/RUNBOOK.md) as question cards with a pick, and
  are said in chat too. A card's status goes from `question` to `answered`; Lemay answers in a comment. A session
  on the other account cannot open the Desk, so the main session places its cards. Lemay wants pushback and welcomes questions
  about earlier decisions.
- After changes, refresh the Desk: `python -X utf8 scripts/course_status.py <out.json>` (doc `stats/courses`) and
  `python -X utf8 scripts/plan_flow.py <out.json>` (docs `stats/plan-c0`, `plan-c1`, ... from <out.json>.parts/, sent together in one ArtifactData batch; the Desk joins them, so the plan has no size cap; node states in data/plans/flow-status.csv).
  Then refresh the signed-out copy: ArtifactData `list` on `items` (limit 1000) and `stats` (limit 100) with out_dir
  `<dir>`, run `python -X utf8 scripts/desk_snap.py <dir> <folder holding desk.html>`, and republish the Desk page
  with `files: {"snap.json": "<that folder>/snap.json"}`. Viewers who are not signed in see only this copy (no
  comments, no live updates), so skipping it leaves the shared link showing old data.
  When a review step closes, add its result to data/plans/flow-results.csv (node, then two or three sentences:
  findings per reader, main fixes, what went to Lemay).
- Parked work gets a row in data/plans/later.csv; mark a row done rather than deleting it, and act on any row whose
  trigger has passed.
- Stale notes are expected often. A note that waits on other work starts `Pending(<file>, <file>#<text> or <plan
  node>):`; `python -X utf8 scripts/stale.py check [files]` fails a marker whose work has landed. When a layer
  lands, run it and rewrite what it flags.
