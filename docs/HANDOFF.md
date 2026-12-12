# Handoff: the current state

Where the work stands and what to do next, as of 2026-12-08 (every frame, scope and core unit plan green; social
studies sections K to 4 green; the open issue workflow covers every subject outside the core four). The reasons behind
decisions are in the decision log,
[agents/decisions/DESK-ANSWERS.md](agents/decisions/DESK-ANSWERS.md). If another page disagrees with this one, find
which is stale, fix it and say so.

Where every kind of file lives and who writes it: [../data/homes.csv](../data/homes.csv) (`scripts/homes.py kind <path>`). How to make a change that reaches past one day: [CHANGES.md](CHANGES.md).

## State now (re-baselined 2026-12-08)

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
- **Unit plans of the four core subjects are all green** (2026-12-07 and 12-08): social studies 138, science 88, ELA
  73, math 98 (PRs #623, #629, #635 to #639, #651). Open items:
  [reviews/unit-reads-open-items-2026-12-07.md](reviews/unit-reads-open-items-2026-12-07.md).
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
- **Arts and Music unit plans: the pilot is Music K to 2** (issue #658; Gemini writes, Claude final-reads; kit in PR
  #657). The other arts K to 2 courses open after it, then 3 to 5 and up. The other chain subjects have no unit-plan
  kit yet (`unit_skeleton.py` covers core and arts only), so their unit layers wait for the lead.
- **Codex: the waterfall run** (Lemay, 2026-12-11; thread "Plan the Codex 3x push on the new model"): unit lanes
  (unit_lanes.py) plus one sections-and-days lane per subject (codex_lane.py: core four and the chain run subjects),
  keys after days (kit 18), each chain course one grade behind green units, the library K pilot first. Frozen
  foundation during the run: no Gemini work, no Claude work beyond the planned green reads. Every Codex job runs
  gpt-6.3-astra at high since Dec 11 22:13 MST, xhigh cost 2x tokens per job (env overrides in codex_lane.py). Soft stop at 1% left (CURIO_SOFT_FLOOR; Lemay Dec 11). Any Codex restart needs Lemay's
  typed OK in the PC thread.
- **Owner calls are delegated** (Cory, 2026-12-02): Claude decides triage owner calls, rigor first, then the cheaper
  option; only foundational ones (course structure, what a course is for, policy) go to Cory.
- **Soft reference year** (Lemay, 2026-12-07): docs/courses/CALENDAR.md is the shared 160-day grid,
  scripts/school_year.py the report-only day budget and late cross-subject lean flags, shown at /ops/year/. Never a
  gate.
- **Shared word list** (data/plans/vocabulary.csv): seeded for every band (later.csv L130); word marks go into a day
  only at its next edit or read.
- **One source for answers:** science K's exit and assessment keys are built from items.csv (scripts/keypages.py);
  other courses convert when they reach key reads (social studies K to 4 done).
- **Science K, the go-live pilot:** open are the K and 1 progression re-reads and the picture art (manifest
  data/art/science-kindergarten/manifest.csv, 369 pictures; none on main yet). **Science grade 2:** three drawn cards
  for a blind read (issue #353, `outside-ok`).
- **Work board:** curioclass.org/ops, rebuilt from main on every push by .github/workflows/ops.yml (scripts/ops_board.py to R2, served by worker/index.js; noindex, unlisted), not by the site deploy. Hatched blue cells (h) are Codex-read but held by the chain; the bubble says which grade or layer they wait for.
- **Accessibility:** scripts/a11y scans the key pages in CI (`--strict`, not a required check).
- **Funding outreach** is active: [funding/OUTREACH-PLAN.md](funding/OUTREACH-PLAN.md), Part 6. Cory sends everything.
- **Parked:** later.csv, open rows. Older paused work is described in the history files.

Courses run by [COURSE-RUN.md](COURSE-RUN.md); [PRODUCTION-PATH.md](PRODUCTION-PATH.md) is the record of why the four core subjects were planned top down, one layer at a
time, before more days are written.

- **Progressions** (step 1): done for all four core subjects, K to 12, in data/progressions/.
- **Course frames** (step 2): done for all 52 core courses (docs/courses/<course>/frame.md, totals in
  data/plans/frames.csv). Baseline 1 is closed. The after-core frames were done 2026-11-26 (117 courses framed).
- **Scopes and sequences** (steps 3 and 5): all 52 written, read by the expert and by Codex, fixed and through a
  structure pass (docs/courses/<course>/scope-and-sequence.md, data/plans/<course>/days.csv). The scope gate prints
  no rule 2 notes (social studies fixed 2026-11-15, later.csv L28).
- **Unit plans**: all four core subjects green (2026-12-07 and 12-08, above). Brief templates: project files curriculum/<subject>-unit-reads/BRIEF.md ([pipeline/FINAL-READS.md](pipeline/FINAL-READS.md)).
- **Section plans and days**: the ladder runs wrote section plans and days for science K to 3 (328 days) and social studies and ELA K to 3 (1,056 days), all fixed and gated (above); the probe sections (US History I 5.2, World History I 3.4, science grade 5, Algebra II, ELA grade 11, science grade 7) have section plans only or a few days. Grade 4 math's older plans and 48 days, made under the retired pilot plan, are held for math's units (PRODUCTION-PATH; rework list in L13). The Codex draft days (math kindergarten, science grades 4 and 5, social studies grades 4 and 5, part of ELA grade 4) are on main and unread (L105, paused).
- **The site**: live but not marketed (marketing starts when all curriculum is written and tools are beyond 75 percent complete, Cory 2026-11-24). scripts/course_pages.py builds hidden course and unit pages for all 52 core courses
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

1. **Grade 5 social studies days, units 4 to 10** (DAY-WRITER rules 18 and 19, keyprep in the gate), then their key
   reads; the grade 3 day 159 photograph (open items).
2. **Section plans for the other core subjects,** grade by grade from K, with the key loop and its prep checks from
   the start (science, ELA, math), on Lemay's go.
3. **Arts and Music unit plans:** the Music K to 2 pilot (#658), Claude's final reads, the brief tightened, then
   the other K to 2 courses open to outside work by themselves once music K to 2's unit plans are green.
4. **Unit plans for the other chain subjects** (computer science, health and PE, library, SEL, ELD, CTE): the kit is
   built (data/kits/subjects.csv, scripts/kit.py, the generic adapter; every course's skeleton builds). Next: the
   pilot, library and research skills K unit plans, written with `kit.py brief unit write` and final-read with
   `kit.py brief unit final`; its lessons go into docs/pipeline/kits/; once it is green the layer opens to outside
   work in the other generic subjects by itself. The health K to 2, PE K to 2 and SEL 3 to 5 frames are green again
   (delta reads, PR 687).
5. **Science K to 3 to live:** every node read and stamped green, picture art made and checked, then Cory's word to
   add them to course_pages.SHOWN_COURSES. Live course pages stay noindex until all curriculum is written.
6. **Tools, steps 2 to 5 of Track 1:** once every unit plan of every subject is written, and on Lemay's go: one brief per
   instrument, then the parts bin, then one proven tool per class. Until then only the instrument list runs, and new
   tools come in by a tool-asks.csv row whenever a plan needs one (Desk cards q-tools-1 to 3, 2026-12-09).
7. **Before any course goes live:** the watch items in later.csv L101 and the course's stage 7 finish.

## How to start

Read [AGENTS.md](../AGENTS.md), then COURSE-RUN.md (PRODUCTION-PATH.md for background), [GLOSSARY.md](GLOSSARY.md), the decision log and
[BASELINE.md](agents/decisions/BASELINE.md). The pipeline guide is [pipeline/README.md](pipeline/README.md).

The folders (the truth is the GitHub repository, branch `main`):

| Folder | Branch | Who works there |
|---|---|---|
| `S:\CurioClass` | `main` | Cory's PC checkout: the Codex readers read it, so it stays on main and is never edited while they run |
| `S:\CurioClass-sources` | none | Base texts and references (AGENTS.md) |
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
| docs/funding/ | Funding: OUTREACH-PLAN.md (plan, queue, tracker), SCALE.md (counts and sends), CONTACTS.md, PROSPECTS.md, LEGAL-HOME.md |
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
- Codex runs by script, with no clicks: the read runner night_reads.py (project shared files), the lanes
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
