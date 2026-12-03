# Handoff: the current state

Where the work stands and what to do next, as of 2026-12-02 (Codex pool spent; clean slate for the reset). The reasons behind decisions are in the decision log,
[agents/decisions/DESK-ANSWERS.md](agents/decisions/DESK-ANSWERS.md). If another page disagrees with this one, find
which is stale, fix it and say so.

Where every kind of file lives and who writes it: [../data/homes.csv](../data/homes.csv) (`scripts/homes.py kind <path>`). How to make a change that reaches past one day: [CHANGES.md](CHANGES.md).

## State now (re-baselined 2026-12-01)

The older dated entries are in [reviews/handoff-history-2026-12-01.md](reviews/handoff-history-2026-12-01.md).

- **How work lands.** Nothing pushes to main. Units are claimed with a `unit/<course>-uNN` branch, lanes push
  `lane/<subject>` and `lane/sections-<subject>`, other lead work goes on `lead/<topic>`; each merges by pull request
  once its `gate` check shows 0 new failures (AGENTS.md, "Who commits"). The lead merges with admin override.
  New orphans never fail the gate. Every passing push to main deploys (.github/workflows/site.yml); no course is
  shown yet (course_pages.SHOWN_COURSES is empty), and science K to 3 go live first, on Cory's word.
- **Green means read.** Read stamps are on (later.csv L182; AGENTS.md, "Reads and stamps"). Each layer turns green
  only from a passing read stamped on its exact files, and the Dashboard shows the workflow colors, plus triaged, fix PR
  open and fix merged after a failed read (2026-12-02).
- **Work board** (2026-12-02): curioclass.org/ops is the Desk Dashboard, Stage by stage included, rebuilt from main on
  every deploy (scripts/ops_board.py, noindex, unlisted, no question cards). It needs no hand refresh; the Desk
  itself still does. The night run's 308 unfiled failed reads were filed with `stamp.py sweep --write`.
  [GREEN-PLAN.md](GREEN-PLAN.md) is superseded by this.
- **Course chain test: Arts and Music** (2026-12-02, AGENTS.md "Course chain", scripts/chain.py). Its 20 courses
  run top down from their progression slices; the gate locks layers below one that is not green, and the chain
  workflow keeps one issue per course with a sub-issue per layer. Lemay works it with Gemini as the writer, one pull
  request at a time, starting at the progressions. Gemini and Codex reads are contributor reads (a passing one makes
  a node ready); Claude does every final read, the only kind that turns a chain node green (AGENTS.md, "Trusted
  final reads"). Arts and Music lines come from
  `chain.py queue`, not `stamp.py queue`.
- **Codex, 2026-12-02 burn (stopped).** The token pool was spent on purpose before the reset. Every PC task
  (CurioReads-prog, -other, -extra, CurioFix, CurioLane-math, -ela, CurioSupervisor) is disabled, not deleted.
  Results: 81 of 90 progression lines read, all FAIL with findings; 62 triages (361 align, 80 owner, 1 disagree);
  83 owner calls decided by Claude under Cory's delegation (owner-decisions.txt), none foundational. Fix PRs:
  #294 to #330, applied by the fix pool. Every report, triage, fix report and the runner scripts are in
  [reviews/codex-night-2026-12-02/](reviews/codex-night-2026-12-02/) and scripts/codex-night/ (PR #331).
- **Owner calls are delegated** (Cory, 2026-12-02): Claude decides triage owner calls, rigor first, then the cheaper
  option; only foundational ones (course structure, what a course is for, policy) go to Cory.
- **Writing lanes** stay off. `section_run.py draft <subject>` (PR #292) drafts only units with nothing written;
  it is not used after the reset (top-down only).
- **Science K, the go-live pilot.** Plan-read findings fixed under the hard-fault rule (PRs #91 to #107). Open:
  picture art (manifest data/art/science-kindergarten/manifest.csv, made on the PC by Codex from
  art-brief-science-k.md; `scripts/page_length.py` reports picture pieces that may print past two sides, report only).
- **Science grade 2 key fixes** (PRs #29 #33 #36 #39 #43 #45) are held: each waits for a blind re-read of its fixed
  items, then the lead restamps those days and merges.
- **Funding outreach** is active: [funding/OUTREACH-PLAN.md](funding/OUTREACH-PLAN.md), Part 6. Cory sends everything.
- **Parked:** later.csv, open rows. Older paused work (the local-model pilot L147, the consolidation steps 5 and 6,
  the probes) is described in the history file.

Courses run by [COURSE-RUN.md](COURSE-RUN.md); [PRODUCTION-PATH.md](PRODUCTION-PATH.md) is the record of why the four core subjects were planned top down, one layer at a
time, before more days are written.

- **Progressions** (step 1): done for all four core subjects, K to 12, in data/progressions/.
- **Course frames** (step 2): done for all 52 core courses (docs/courses/<course>/frame.md, totals in
  data/plans/frames.csv). Baseline 1 is closed. The after-core frames were done 2026-11-26 (117 courses framed).
- **Scopes and sequences** (steps 3 and 5): all 52 written, read by the expert and by Codex, fixed and through a
  structure pass (docs/courses/<course>/scope-and-sequence.md, data/plans/<course>/days.csv). The scope gate prints
  no rule 2 notes (social studies fixed 2026-11-15, later.csv L28).
- **Unit plans**: all 259 science, ELA and math units have skeletons (scripts/unit_skeleton.py); social studies has 138 plans, read twice, fixed and through a structure pass. Judgement fields are filled at each course's run, and the ladder grades (K to 3) are done (math Goal maps: later.csv L102).
- **Section plans and days**: the ladder runs wrote section plans and days for science K to 3 (328 days) and social studies and ELA K to 3 (1,056 days), all fixed and gated (above); the probe sections (US History I 5.2, World History I 3.4, science grade 5, Algebra II, ELA grade 11, science grade 7) have section plans only or a few days. Grade 4 math's older plans and 48 days, made under the retired pilot plan, are held for math's units (PRODUCTION-PATH; rework list in L13). The Codex draft days (math kindergarten, science grades 4 and 5, social studies grades 4 and 5, part of ELA grade 4) are on main and unread (L105, paused).
- **The site**: live but not marketed (marketing starts when all curriculum is written and tools are beyond 75 percent complete, Cory 2026-11-24). scripts/course_pages.py builds hidden course and unit pages for all 52 core courses
  (`SHOWN = False`); the design is [SITE-DESIGN.md](SITE-DESIGN.md). Day pages will be one source file per day,
  published as one page per section with each day as an anchor (settled 2026-11-15, see DESK-ANSWERS).
- **Tools**: the catalog is deferred (not a focus now, editable when a plan needs it) until consolidation step 5 items 2 to 4 and 6, the Codex queue's builds included. Recess games are active (Lemay, 2026-12-02): they take outside work through `outside-ok` issues. Live tools stay live and claim no course
  coverage (BASELINE rule 26).

By course: [COURSES-STATUS.md](COURSES-STATUS.md) (generated; never edit by hand). By step: the Desk Dashboard's
plan flow, drawn as the seven stages of [COURSE-RUN.md](COURSE-RUN.md) for all 118 active courses (core bright,
core electives and other subjects faint), node states in data/plans/flow-status.csv. Parked work: data/plans/later.csv.

## Next steps, in order

Every course runs by [COURSE-RUN.md](COURSE-RUN.md); PRODUCTION-PATH.md is the record of why the core was planned
top down.

1. **After the Codex reset, top down and slow** (Cory, 2026-12-02). Small pools, about 4 workers, progression
   only, no lanes, no supervisor; pause if usage passes about 70 percent before mid-week. Order:
   1. Sync S:\CurioClass to main. Land or repair any fix PR still open (repairs first, Codex fix pool at 2 workers).
   2. Re-read every progression a fix PR changed (rereads-pending.txt in the night folder: science 5 to 11, math 2,
      4, 5, 7, 8, 10, 12, ELA 1, 6, 8, social studies K, plus whatever merged after it). PASS lines get stamped.
   3. Re-run the fix lines left open at the limit (the progx science line, whose PR #303 was closed for conflicts,
      and the lines listed open in fix-prs.txt), then the 9 unread progression lines (SEL 9 to 12, health and PE
      K to 8; Arts and Music stays with Gemini) and the 17 open triage lines.
   4. Only when a subject's progression is green do its scope reads start (the tree rule).
2. **Science K to 3 to live:** every node read and stamped green, picture art made and checked, then Cory's word to
   add them to course_pages.SHOWN_COURSES. Live course pages stay noindex until all curriculum is written.
3. **Progression findings**: align fixes land by PR once the gate passes; owner calls are Claude's (above).
4. **Science grade 2:** blind re-reads of the fixed items, restamp those days, merge the six held PRs.
5. **Before any course goes live:** the watch items in later.csv L101 and the course's stage 7 finish.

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
| docs/BUILD-PLAN.md, docs/TOOL-BINS.md | Tool build waves; the tool bins (generated; the tool catalog is deferred) |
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
