# Handoff: the current state

Where the work stands and what to do next, as of 2026-12-03 (Codex paused after the rubric rewrite; Arts and Music frames at final read). The reasons behind decisions are in the decision log,
[agents/decisions/DESK-ANSWERS.md](agents/decisions/DESK-ANSWERS.md). If another page disagrees with this one, find
which is stale, fix it and say so.

Where every kind of file lives and who writes it: [../data/homes.csv](../data/homes.csv) (`scripts/homes.py kind <path>`). How to make a change that reaches past one day: [CHANGES.md](CHANGES.md).

## State now (re-baselined 2026-12-03)

The older dated entries are in [reviews/handoff-history-2026-12-02.md](reviews/handoff-history-2026-12-02.md) and
[reviews/handoff-history-2026-12-01.md](reviews/handoff-history-2026-12-01.md).

- **How work lands.** Nothing pushes to main. Units are claimed with a `unit/<course>-uNN` branch, lanes push
  `lane/<subject>` and `lane/sections-<subject>`, other lead work goes on `lead/<topic>`, outside work on
  `outside/<issue>-<name>`; each merges by pull request once its `gate` check shows 0 new failures (AGENTS.md, "Who
  commits"). Open pull requests with auto-merge on; the gate takes about 25 minutes. The lead merges with admin
  override when the review rule blocks. Every passing push to main deploys (.github/workflows/site.yml); no course is
  shown yet (course_pages.SHOWN_COURSES is empty), and science K to 3 go live first, on Cory's word.
- **Green means read** (AGENTS.md, "Reads and stamps"). Each layer turns green only from a passing read stamped on
  its exact files. Renumbered days keep their reads when their text is unchanged (PR #355).
- **Only Claude turns a layer green** (Lemay, 2026-12-03, PR #361). Every other model (Gemini, Codex, outsiders)
  writes, reads and fixes up to "ready for final read" (Dashboard blue q); Claude's final read turns it green, and a
  failed final read reopens the issue. The gate enforces this (signed commits, `chain.py trust`) for Arts and Music
  only. In every other subject Claude still does the final reads, by `stamp.py accept`, outside the gate, until the
  rollout (Next steps, 2).
- **Work board:** curioclass.org/ops is the Desk Dashboard, rebuilt from main on every deploy (scripts/ops_board.py,
  noindex, unlisted). Stage by stage has one cell per read unit (PR #354). It needs no hand refresh; the Desk itself
  still does.
- **Arts and Music chain** (AGENTS.md, "Course chain"; Gemini writes and reads, Claude final-reads). All 20
  progression slices are green (19 carried, Music 3 to 5 final-read PASS in PR #366). Frames: Gemini's reads landed
  in PRs #357 to #378; 15 frames are ready for Claude's final read, and 5 failed Gemini's read and are open for its
  fix (media arts K to 2, 3 to 5 and 9 to 12, theater 3 to 5 and 6 to 8). `chain.py queue --final` lists the ready
  ones. The arts lens Cn10 line and the VA 6 to 8 frame's Benin fact landed in PR #356; the same Benin wording in VA
  6 to 8 scope-and-sequence.md (line 86) and days.csv (day 65) waits until that frame is green.
- **Codex: paused 2026-12-03, rubric rewritten.** Round one (Dec 3, 07:02 to 11:14 Denver) ran with auto re-read
  (PR #392): fix PRs #393 to #428, 29 progression re-reads, 0 PASS. Cause: the progression rubric failed a slice for
  any course-page mismatch and fresh readers never converged. PR #436 rewrote it: layers align up (AGENTS.md), a
  progression read fails only on a hard fault in its own rows, course-page mismatches go under "For the lower
  layers", and lower reads flag "For the layer above" as owner calls. Science K got a Claude final read (PASS, branch
  `lead/final-reads-progressions`). STOP, STOP-FIX and STOPPED.txt are in place; CurioReads-prog, -other and CurioFix
  are disabled; hold.txt holds the plan lines and second-round re-reads. Before a restart: set aside
  _scratch/codex-night/failed.txt (its fail counts are from the old rubric and would flag slices at 3), and get
  Lemay's typed OK in the thread. The Dec 2 burn results are in
  [reviews/codex-night-2026-12-02/](reviews/codex-night-2026-12-02/); branch `lead/fix-progx-science` is kept.
- **Owner calls are delegated** (Cory, 2026-12-02): Claude decides triage owner calls, rigor first, then the cheaper
  option; only foundational ones (course structure, what a course is for, policy) go to Cory.
- **Writing lanes** stay off; top down only after the reset.
- **Science K, the go-live pilot.** Plan-read fixes and the K and 1 progression fixes are merged (PRs #91 to #107,
  #126, #127). Open: the K and 1 progression re-reads (v89, v90, queued for the reset) and the picture art (manifest
  data/art/science-kindergarten/manifest.csv, 369 pictures; the Codex art run from art-brief-science-k.md has not
  run, and no art is on main).
- **Science grade 2:** PR #129 merged, every fixed item re-read and passed, days restamped. Left: s06-X61c, s07-X69a
  and s07-X69b need drawn cards before a blind read (issue #353, `outside-ok`).
- **Accessibility:** scripts/a11y (PR #380) scans the key pages in CI (PR #384). The contrast tokens and the library
  reader labels were fixed (PR #383, issue #382 closed), so the scan now runs `--strict`: the a11y job turns red on
  any violation, but it is not a required check.
- **Outside work** comes through `outside-ok` issues (CONTRIBUTING.md). The daily triage check is on hold until there
  are outside workers.
- **Funding outreach** is active: [funding/OUTREACH-PLAN.md](funding/OUTREACH-PLAN.md), Part 6. Cory sends everything.
- **Parked:** later.csv, open rows. Older paused work (the local-model pilot L147, the consolidation steps 5 and 6,
  the probes) is described in the history files.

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

1. **Arts and Music frames.** Claude final-reads the 15 ready frames (`chain.py queue --final`), filed from a cloud
   session with `stamp.py accept --final`; Gemini fixes and re-reads the 5 failed ones. Each green frame opens its
   scope; fix the VA 6 to 8 Benin wording once that frame is green.
2. **One more Codex week, then the rollout** (Lemay, 2026-12-02). After the reset, Codex runs top down through the
   runner script (night_reads.py v5, project shared files, RUN-v5.md), with no GitHub issue steps outside Arts and
   Music; Claude does the final reads outside the gate. Small pools, about 4 workers, no lanes, no supervisor; pause
   if usage passes about 70 percent before mid-week; run fixes beside reads from the start and size readers to what
   fixes and re-reads can absorb. Order:
   1. Lemay's typed OK. Then, from S:\CurioClass with nothing running, the one-time bootstrap (the PC's `_scratch`
      copies predate pc_sync.py): `git fetch origin main && git show origin/main:scripts/codex-night/pc_sync.py >
      _scratch\codex-night\pc_sync.py && python -X utf8 _scratch\codex-night\pc_sync.py --install`. It sets local
      edits aside (generated files reset, the rest stashed), fast-forwards main and copies every runner script and
      wrapper from scripts/codex-night/ (pools at 2 workers). From then on every pool wrapper runs pc_sync.py first and
      starts only on a checkout at origin/main. Then remove `STOP` and enable the tasks.
   2. Re-read every progression a fix PR changed (rereads-pending.txt in the night folder, plus v89 and v90), then
      re-run the open fix lines (progx science from `lead/fix-progx-science`, the lines open in fix-prs.txt), the 9
      unread progression lines (SEL 9 to 12, health and PE K to 8) and the 17 open triage lines.
   3. A subject's scope reads start only once its progression is green.
   After that week: roll the open-issue workflow and the gate-enforced final read out to every subject, opening only
   each course's workable layer and carrying the existing greens over.
3. **Science K to 3 to live:** every node read and stamped green, picture art made and checked, then Cory's word to
   add them to course_pages.SHOWN_COURSES. Live course pages stay noindex until all curriculum is written.
4. **Science grade 2:** draw the three cards in issue #353, blind-read them, restamp.
5. **Before any course goes live:** the watch items in later.csv L101 and the course's stage 7 finish.
6. **At the pause after the math frames** (Lemay, 2026-12-04; background in the thread "Assess alignment to K-12
   architecture papers"):
   1. **One source for answers, pilot on science K.** Turn the 39 key-*.md pages into item rows in
      data/plans/science-kindergarten/items.csv and build the key pages at build time; where a key and its day disagree,
      the key is changed to agree. Measure the effort before any other course.
   2. **Shared word list, the other bands.** Science K-2 is seeded (band k2, 130 rows, later.csv L130). Seed 3-5, 6-8 and
      9-12 the same way (course ledger term rows plus the Word Wall, one sense per word, light check), then math K-2.
      Word marks still go into a day only at its next edit or read.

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
