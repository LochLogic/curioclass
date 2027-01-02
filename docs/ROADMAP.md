# Roadmap

Rewritten fresh 2026-12-08 (Lemay, Desk q-closeout-1: "please ensure the roadmap is up to date with a fresh
re-write"). The text it replaced is docs/archive/ROADMAP-history-2026-12-08.md; older history is in the 2026-11-22 and
2026-11-11 archives beside it. Nothing in an archive is current.

This file holds the order of work across every track, and nothing else. The state today and the next action:
docs/HANDOFF.md. How a course is made: docs/COURSE-RUN.md. What Curio Class is for: docs/FOUNDATION.md and
docs/VISION.md. The bar: docs/ADOPTION-BAR.md. Each track's design detail stays in its own plan, linked below. When
an item starts, finishes or moves, update it here.

## Goal

A teacher can run any course on Curio Class from the first day to the last, free, with no account, and the course
would stand up to a state adoption review (FOUNDATION section 1). The courses together cover what an American public
school teaches from kindergarten to grade 12. Free for good: no paywall, no accounts, no ads, no tracking. Every
course is finished to the bar; breadth is where the site ends up, not a reason to spread thin.

## Where it stands (2027-01-01)

<!-- progress:begin (scripts/progress.py writes this) -->
**Lessons written: 6,749 of 16,747 (40.2 percent).** Core courses: 5,317 of 7,544 (70.4 percent). Counted 2027-01-02; the live count is on curioclass.org/ops.
<!-- progress:end -->

- **Planning is written and read from the top down** in every active subject but the arts: progressions, frames, scopes
  and unit plans. World languages stay shelved.
- **Arts and Music starts again from a new design** (Lemay, 2026-12-29): 51 shorter courses replace 20 band courses
  (docs/courses/arts/PROGRAM.md). Progressions, all 51 frames and the 14 K to 5 scopes are written and read; the first K to 5 unit
  plan and the grades 6 to 12 scopes come next.
- **46 courses are written in full,** among them every core course from kindergarten
  to grade 5. Another 15 are part written.
- **Codex writes, reads and fixes; Claude gives the final read** (docs/HANDOFF.md, "How the work runs now"). The core
  push of 2026-12-31 closed on 2027-01-01 with 138 new lessons; the next one can start when the Codex pool refills on 2027-01-07. Claude's final reads are the limit on speed.
- **Every subject outside the core four runs as a course chain** built from the kit (AGENTS.md, "Course chain").
- **Tools are on hold** until Lemay approves a design from the tools study.
- **Work lands only by pull request** through the gate, one combined request about every three hours during a push;
  every passing push to main deploys. The site is live, not marketed, and shows no course yet.

The state in detail and the next action: docs/HANDOFF.md. Everything parked: data/plans/later.csv.

Counts by course: docs/COURSES-STATUS.md. The live board: curioclass.org/ops. Parked work: data/plans/later.csv.

## The way forward (2026-12-22)

Approved by Cory 2026-12-21, after the cleanroom review. The working plan, job queue and where each finding goes:
[2026-12-22-forward-plan.md](pipeline/shared/plan-docs/2026-12-22-forward-plan.md).

| Phase | What | Ends when |
|---|---|---|
| 1. Repair the base | Lesson publishing, public facts, checks, the lane pull requests, wrong facts, better writing rules, a planted-fault test | The queue's J1 to J7 are done and live |
| 2. New days and course fixes | New lessons through the lanes, lowest grade first; the backlog's course fixes beside them | Runs on; about half of every pool |
| 3. Tools study and site | A full study of what needs a tool, how tools teach, and how they are organized and built; search, link previews, sample packets | Cory approves a tool design |
| 4. Regular work | Close open work first, then lessons, the approved tools and the site at a steady weekly pace | Standing |

Phases 1 to 3 overlap: wide writing waits only for the better writing rules and a passing pilot, and the study starts
at once.

## The course work: the order

Every course runs by docs/COURSE-RUN.md. Layer work goes serially up through the grades, lowest first, and layers
align up (AGENTS.md).

1. **Core subjects first** (math, ELA, science, social studies), then the 6 core electives, then the other subjects.
   This sets the priority, not the scope: only the four core subjects run until Lemay opens something
   else (2026-12-31), even when a core lane runs dry.
2. **Section plans and days, a grade at a time**, with the key loop from the start (COURSE-RUN stages 5 and 6).
3. **Each course's finish** (stage 7): one assessment plan, a coherence pass, art and voice, the tools its sections
   name, the final reads, the owner's sign-off. Before any course goes live: later.csv L101.
4. **The other subjects' layers** from the kit, serially by grade band: unit plans are written;
   sections and days are under way (the day hold ended 2026-12-15).

| Subject | Done | Next |
|---|---|---|
| Social studies | Days K to 5, World Geography I, World History I and US History I; part of World Geography II, civics and World History II | Finish the three part-written courses |
| Science | Days K to 8 and biology; part of chemistry | Chemistry; K to 3 to live (picture art, the owner's word) |
| ELA | Days K to 6; part of grade 7 | Grade 7, which opens grade 8 and then 9 and 10 |
| Math | Days K to 6; part of grade 7 | Grade 7, then grade 8 and algebra I as their gates open |
| Core electives | Unit plans | Sections, after the core courses they build on |
| Arts and Music | The new program: 51 courses approved 2026-12-29; progressions, frames, and scopes for K to 5 | Unit plans, lowest grades first, and the later scopes |
| CS, health, PE, library, SEL, ELD, career | Days: CS K to 3, library K to 4, PE K to 2, health K to 2, career 6 to 12; part: SEL and ELD K to 2, ELD, PE and health 3 to 5, CS 4, library 5 | Finish the part-written courses, then the next grade band |

## The layers

| Layer | What it is | Its home |
|---|---|---|
| 1. Foundation | What Curio Class is for, the promises, the bar | docs/FOUNDATION.md |
| 2. Standards | What must be learned; not ours to change | data/standards/ |
| 3. Approach to teaching | How students learn here and why | docs/APPROACH.md and a page per subject  |
| 4. Progressions | What each grade owns, assumes and hands on | data/progressions/ |
| 5. Frame, scope and sequence | What a course is; every day of its year in order | docs/courses/<course>/, data/plans/<course>/days.csv |
| 6. Unit and section plans | The checks written first, what each day is for | docs/courses/UNIT-PLAN.md; docs/courses/<course>/ |
| 7. Days, tools, print, checks | What students and teachers touch | docs/courses/LESSON-DAY.md; courses/ |

## What a finished course holds

COURSE-RUN stage 7 checks every item; no step may call a course done on tools alone.

1. A scope and sequence that accounts for every day (160 full-year, 80 half-year), gap days named.
2. Sections for every day, with daily plans and teacher pages.
3. Every standard taught in full by a verified live tool or a section lesson.
4. Assessment at three sizes: in tools, in every unit (readiness, a short check, an end-of-unit test with a key that
   says what each wrong answer means), and course-level checks each followed by a respond day.
5. English learner supports in every tool and on every teacher page.
6. Access: hooks, an automated access check, a keyboard-only play; print reads in black and white.
7. The agent reads (answer key, safety, sensitivity, rights, Spanish), each by a fresh agent.
8. Honest public claims: taught, practiced or shown per the ledger, never more.
9. A cold read of the whole course by the curriculum expert.
10. Accessibility conformance to WCAG 2.2 AA (the level scripts/a11y scans and the accessibility page promises), for the site, tools and print.
11. A versioning and errata rule for a live course.
12. A course-level teacher guide with pacing options, the shorter path among them.
13. A state alignment document (one worked crosswalk on the first finished course).

Later, not part of a course's finish now: Spanish student materials (later.csv L60; family notes are already in
English and Spanish) and a print-volume count per student.

## Track 1: Tools

Detail: FOUNDATION section 6 (the six classes), data/instruments.csv and scripts/instruments.py (the list, demand and
gaps), docs/TOOL-CONTRACT.md (what every tool must do). The decision and its reasons: DESK-ANSWERS 2026-12-09.

- **State.** The per-topic catalog is a parts bin, not a queue: nothing is deleted, live tools stay live and claim no
  course coverage, and no catalog row is built because it exists. Demand comes only from plans and days, through
  the instrument list. Fixes that hold whatever happens (a wrong fact, a broken control) go ahead.
- **On hold for the tools study** (Cory, 2026-12-21). What a tool is for, what needs one, how tools are organized,
  linked to lessons and built are all open again, and no earlier tool rule is firm. The study is phase 3 of the
  forward plan. Until Cory approves a design, nothing is built, removed or reshaped (a wrong fact or broken control
  may still be fixed), and new days record their hardest idea to see in place of asking for a tool. The order below
  (Lemay, 2026-12-09, Desk cards q-tools-1 to 3) is what the study starts from; step 1 is done, steps 2 to 5 wait:
  1. **The instrument list and its gate check.** Done (PR 703): 129 instruments; every days.csv tool name resolves;
     the check binds, a writer brings in a new tool with one row in the course's tool-asks.csv, and the lead
     adopts it into the list with `instruments.py adopt <course> <instrument>`.
  2. **One brief per instrument:** what students do with it grade by grade, taken from the days that use it, what
     print cannot do there. The eight-point admission test (loop sentence, swap test, world feedback, guess-proof,
     several ways to be right, ladder and fade, nothing bolted on, bridge out) is a draft guide, not a locked bar.
  3. **Open the parts bin per brief:** engines, art, specs that become presets or challenge sets, finished builds.
     Whatever no brief asks for stays where it sits.
  4. **Prove one of each class end to end** with real days: the number line, one key science model, the practice
     engine (designed to be engaging, its look and play serving the idea; the balance is found in the prototype),
     and whether to promote the curiosities that answer named asks (Graph Studio, Microscope Bench, Living Earth,
     Circuit Bench, Sky Dome, Voice Lab), decided then with the full demand. A play test with children waits until
     there are testers.
  5. **Scale only what passed,** course by course as each reaches its finish: key tools first, then light ones.
- **Asked for by a plan now:** Region Map Maker (issue #690; the frame's Pending marker fails the stale check when
  it lands); the US History I day 79 map and World History I unit 3 outline maps (later.csv L52, L55).
- **Held for a deeper dive:** the units whose asks may be missing (data/plans/instrument-gaps.csv, by strongest
  reason), if the collection feels light. Leftovers: later.csv L39 and L111.
- **Waiting with tools:** the teacher-notes backfill, the held collections (ASL after L93, Spanish, hard history,
  growing-up-q-a), queued concepts in data/concepts/, shared kit engines once three tools share code (BASELINE rule
  13). The contract audit (#121) covers only tools that survive the brief step, and runs after it.
- **Kept, not refused** (Lemay, 2026-12-09): tools for PE and SEL, comprehension and vocabulary games, and tools
  that give feedback on writing or talk (as the paragraph-building game does) stay open; each still meets its
  course's frame and the tool contract. The one refusal: no role play or simulation on hard history. The 153
  built-but-not-live tools wait; nothing is deleted until it is known to be useless or redundant.
- **Outside tools** (Lemay, 2026-12-09): a plan may name a free, account-free outside tool; the plan then is to
  reimagine it as our own and bring it into the site, so each one is also an ask.
- **Standing:** every build ends cross-linked, and each milestone closes with a site cohesion pass.

## Track 2: Supply Closet

Detail: docs/SUPPLY-CLOSET-PLAN.md. Parked until a course pulls from it, so its work is shaped by real sections. In
order when it resumes: the Word Wall diagram pass on grades 9 to 12; anchor charts with each new tool; teacher-guide
links, part 2; the topic kit and Sub Day lite; Break Box open items; worksheets open items (docs/WORKSHEETS-PLAN.md,
later.csv L8); Teacher Desk next pieces; Learning Supports (how Curio Class serves students with disabilities is
later.csv L54); the teaching map. Still owed any time: a real-printer test of every print format, the Spanish read
(L253), family game play-tests.

## Track 3: Reading Room

Detail: docs/LIBRARY-PLAN.md. About 700 stories processed; not the source of course texts below the higher grades.
Parked until a course pulls from it. Then: a 3 to 5 pilot of ten stories, enrich and verify in waves of about 50, K
to 2 read-aloud as voices allow, later the Excerpts shelf and Speeches and Documents.

## Track 4: The site

Detail: docs/SITE.md and docs/SITE-DESIGN.md. Live but not marketed. Marketing has two gates (Cory,
2026-12-21): tools may be promoted once the tools study names the ones that fit any design; courses wait until all
curriculum is written and at least 75 percent of the instruments the written days name (data/instruments.csv) are built. Course and unit pages are built but hidden until a course is finished.

- **First course live:** science K to 3, on Cory's word, noindex until all curriculum is written.
- **Any time:** dark mode, a request page for teachers.
- **Before launch:** the credits and attribution wording, with one full credits list in one place (Lemay asked for a
  recommendation across the structure), the Front Office banner and noindex (L70), and whether to
  publish a year-at-a-glance page per grade (L18).
- **Front Office readability, held** (Lemay, 2026-12-12: "lets hold B and C for a while"). Done the same day: the
  Front Office splits each unit's "What students learn" cell into labelled parts (how it is checked, materials, not in
  this unit and so on) at build time, ids as chips, nothing rewritten (front_office.learn_parts). Held:
  - **B. A plain-language summary per unit:** two or three sentences for parents, teachers and leaders, kept in its
    own file beside the frames with the hash of the frame cell it came from, so a changed frame flags it for a
    rewrite. About 1,228 short writes (a Codex lane), each checked to say nothing the frame does not.
  - **C. A plain and planner switch** on the Front Office unit page: plain shows B (or the sorted parts until B
    exists), planner the frame's own words for curriculum designers.

## Track 5: Outreach and funding

Funding work is kept off the public repository (moved to the owner's PC archive 2026-12-12). Funding outreach is active and the owner sends everything. Reach is measured without tracking
(server-side request counts, teacher stories by email; never student analytics). Teacher channels and any wide
announcement wait for marketing to start.

- **Short videos, parked** (owner, 2027-01-01: "not now"). The research is done: what to show, what it costs, the rules, and a
  small first test. It suggests the live tools on screen first, a drawn host second, and never a made-up teacher or parent.
  No video has been made or posted. The report is kept off the public repository, on the owner's PC
  (`drafts/marketing/video-research-2027-01.md`). Picked up from later.csv L335; the gates in Track 4 still apply.

## Track 6: Curriculum beyond the course

Each grown from finished courses:

1. **Tracks:** sections in a year's order with pacing per subject and grade.
2. **The Binder:** a course exported as a link, a zip or an LMS cartridge, content only.
   A **Kolibri channel** is the first offline export: K-3 science lessons and their tools, submitted to the Kolibri
   Community Library (Learning Equality's steps in later.csv L203, 2026-12-16).
3. **Score codes** a student shows the teacher (never called proof), and the **state standards crosswalk** (one
   state outside the Common Core first, CASE as the format).

## Track 7: Recess and Curiosities

- **Recess** (docs/GAMES.md): outside the bar, claims no standard; active, taking outside work through `outside-ok`
  issues. Each game goes live as it passes sign-off.
- **Curiosities** (docs/CURIOSITIES.md): wait with tool building, since they use the same pipeline.

## Track 8: Languages

World languages are shelved (Spanish progression only; ASL waits on later.csv L93, a Deaf ASL reader). Later, a
Languages section grows in wings: first Native languages of this land, partner-led, one community at a time, nothing
written or filled in by AI and nothing gathered without permission; then Latin-alphabet and Cyrillic-script
languages on the same engines. Growing Spanish across the site is L60. The idea
note, with open questions, is [here](reviews/languages-idea-2026-12-31.md) (L334, parked).

## Ideas (documented, nothing planned or built)

- **Culinary Arts side course** (Cory, 2026-11-29; was later.csv L166): really a full online trade school, beside the
  K-12 curriculum, in no course count. It will need some rule exemptions (knives, heat, allergens, food safety,
  alcohol, a minor taking it, hands-on practice with no teacher present); none is granted, and every rule stands
  until the owner settles them. It claims no license or certificate.
- **Study Oak National Academy** (Cory, 2026-11-29; was later.csv L167): its structure, self-led options, funding
  and partners, written up as one dated notes page in our own words (what we could use, what would not fit, why).
  Any change to structure, funding or partners goes to the owner first; reusing Oak material is a separate step
  under its licenses.
- **Beyond School:** ACT/SAT-style practice, then one trade, then certification prep; no trademarks; bar exam prep
  last, with expert review.
- **Classroom projects by standard** (docs/agents/roadmap/CLASSROOM-PROJECTS.md), **Class Cast** live class sync
  (only with funding and someone to run a server), **read-aloud for grades 3 to 12**, **instrument learning paths**
  (recorder first), the **Art Studio** Curiosity (later.csv L11).
- **Time-travel history videos** (Lemay, 2026-12-19; last on the roadmap): short vlog-style videos where a modern
  host "visits" a moment in history and reports from it as if on a phone, in the style of the AI-made series Chloe vs
  History (Jonathan Laramy; we take the format, never its character, name or footage). Waits for better AI video. Each
  video gets accuracy checks before it ships: a script tied to sources, a historian-style read, and on-screen notes
  where the scene is invented. They would serve as hooks for social studies and science history units.

## Thin areas after the worksheet trim (2026-11-04, deal with later)

Lists to look at again, not decisions; cut rows stay in docs/agents/trim/<subject>.csv.

- **ELA one-sheet topics:** 97 topics have one sheet (`MIN_PER_MODULE` dropped to 1 in scripts/check_worksheets.py).
  Choose: give them a second sheet back, or accept one and restore the floor elsewhere.
- **Read and respond cuts** outside ELA (health 39, dance 22, science 20, computer science 18, media arts 18, world
  languages 16): check each class still has reading.
- **Source analysis cuts:** 12 in social studies; no class lost its only one.
- **ASL culture readings:** 33 rows cut; review with the ASL work.
