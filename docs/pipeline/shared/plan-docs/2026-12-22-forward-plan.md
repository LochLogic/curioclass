# Forward plan from 2026-12-22

Approved in chat by Cory, 2026-12-21. This is the working plan and job queue for the push that starts at the Claude
reset (Tuesday 2026-12-22, 13:00 MST) and the regular work after it. It carries out [ROADMAP.md](../../../ROADMAP.md),
"The way forward". It takes in the cleanroom project review of 2026-12-21 (finding ids such as L1 below) and the
[post-burn backlog](../../../reviews/post-burn-backlog-2026-12-21.md) (ids such as B1, C, E1, written "backlog B1").

## The idea

Fix what every page depends on, then write new days under better rules, and study the tools properly before building
any. New days do not stop: they get about half of the pool. The other half pays for repairs, landing and the study.

| Share of the pool | Goes to |
|---|---|
| About 50 percent | New lesson days, with their reads and fixes |
| About 25 percent | Repairs, landing the lane pull requests, course fixes |
| About 25 percent | The tools study, the site, sample packets |

The shares are checked at every 10 percent of the pool. If a track runs out of ready work, its share goes to the next
ready job in the queue, never to work that is not ready.

## Dates

- **2026-12-22, 13:00 MST:** the weekly Claude pool resets and the push starts, by hand. It may use the whole pool.
- **When the pool is empty, and by the end of 2026-12-24:** Cory uses the manual reset in the app (it expires on
  2026-12-25). Anthropic's help page says it refills the limit
  and leaves the weekly reset day alone, so the second pool also ends on 2026-12-29 at 13:00 MST.
- **2026-12-26, 15:17 MST:** the Codex pool resets and the lanes can restart, on Cory's word.

## Working rules for the push

1. **One course, one coordinator.** A coordinator claims the unit branch, owns the course's CSV files and does all git.
   Its writers write only day pages and pieces, one section each. Two coordinators never share a course.
2. **Different eyes.** The agent that writes a section never reads it for a pass. A section plan and its days are read
   together, in one batch, by a fresh reader.
3. **Reads keep up with writing.** No course holds more than three written sections waiting for a read.
4. **Save small.** Commit and push after every section or finished job, so an empty pool loses at most one section.
5. **Land as you go.** No more than three pull requests of a kind open at once. When the limit is hit, finish before
   starting. A pull request stays a draft until its chain lock passes, so red means a real fault.
6. **Proof is the live page.** A fix to something visitors see closes only when the live page shows it.
7. **Nothing is reshaped in tools** until the study is approved. A wrong fact or broken control may still be fixed.
8. **Hold math grade 2 unit 1.** Its pages wait for the second round of reader feedback (later.csv L213).

## The queue

Each job has a ready brief in [2026-12-22-job-briefs.md](2026-12-22-job-briefs.md), with the start order.

### Phase 1: repair the base (first; J1 to J6 start together)

| Job | What | Done when |
|---|---|---|
| J1 Lesson publishing | First save 12 example days and their correct output as a test (A3). Then print the real question where a page now drops its id (L1), stop drawings falling out of 62 math sheets (L7), and bring over only the print fix from PR #1324 | No "Ask." without a question on any built page; 0 shapes outside a picture; the test runs in the gate |
| J2 Public facts | Make the tool counts, home title, funding.json, research, privacy and accessibility pages say only what is true today (T1 to T4, P3, S7); drop the email from the message form when a student writes (G6) | Each statement checked against the live site |
| J3 Checks and runner | The safety scan reads every tool and fails when it reads too few (A1); CSV rows with extra columns fail, and the 5 known ones are fixed (A3); backlog B1 to B17, first B1, B2, B3, B6, B15 | Planted bad cases fail; self-tests pass |
| J4 Land the lanes | Turn auto-merge off on the two held pull requests (ELD #1581, ELA #1652). Settle conflicts and land math #1833 first, then health, PE, SEL, library. Then ELA (rewrite items to the 80 percent rule, L224) and ELD (re-checks, L222) | No lane pull request open |
| J5 Wrong facts and credits | The grade 5 Seminole sheet (L5), the smaller wrong facts (L9), the missing book authors (T6). Then search every course for the same errors | Fixed on the live page and in the source |
| J6 Better writing rules | Kit 21: the 15 repeated faults (backlog E), full sentences and plain words, a cap on steps in place of a cap on words (L2), limits on preparation, printing and marking (L3), slack in the timing (L4), a second warm-up slot for work at least ten school days old (P2) | One pilot section per course passes its first read |
| J7 Planted-fault test | Put known faults in copies of 80 written days and see how many the readers catch (P1, step 1). Copies only, never the live files | A catch rate per fault type; weak types go into the reader brief |

J6 and the pilots come before any wide writing. J7 runs beside phase 2.

### Phase 2: new days and course fixes (as soon as J6 is in)

| Job | Course | Ready now | Then |
|---|---|---|---|
| D1 | Science grade 7 | 115 days with section plans written (22 sections); section 2.3 first, since its last read failed | Science grade 8 |
| D2 | World Geography and Ancient Civilizations I | 82 days with section plans written (22 sections), units 5 to 11 | World Geography II |
| D3 | ELA grade 6 | 32 days in unit 1 (8 sections), after J4 lands ELA | Units 2 to 6: sections, then days |
| D4 | Math grade 4 | Section plans first, after J4 lands math and grade 3 closes | Days, unit by unit |

- **Start with one pilot section per course,** measure its tokens and first-read result, then widen. These are the
  first real numbers for Claude-written days; no target is set until they are in.
- **Every new day records its hardest idea to see.** One row in `data/plans/<course>/hard-to-see.csv` (day, idea, kind,
  note). Kind is one of: moves, hidden, many tries, picture is enough, none. It never names a tool, so no day needs
  rewriting when the study changes the tool list. J6 adds the file kind and its check.
- **C1, course fixes beside the writing:** backlog C (about 330 edits), one pass per course, in courses no writer holds.
  Heavy marking first: ELA grade 5 unit 4 is redesigned so each child has one scored piece and the rest is checked in
  class.
- **C2, by script for all written days** (after J1): the goal, print list and key questions at the top, error letters
  replaced by their meaning, standards and file names at the end (L2).

### Phase 3: the tools study (starts with the push; no building)

Cory's aim: visual tools that go with the lessons, help teachers, parents, homeschoolers and tutors, are at least
semi-fun, and are high quality in content and graphics. How they are organized, what needs one, how they tie to
teaching and how they are built are all open. No earlier tool rule is firm.

**Why the current list cannot settle it.** Writers were told that most days need no tool. Leaving out calculators,
53 percent of planned math days name one, 18 percent in science, and none in ELA, social studies or arts.

| Job | Question | Output |
|---|---|---|
| T1 Sort | What do we have? Play and grade all 83 live tools, and list the other built ones | One table, and about 10 tools that fit any design (these may be promoted early) |
| T2 Need | Where do children need to see something? A fresh sample of days in every subject and grade band, judged without the current tool list, plus the hard-to-see rows | Needs by subject and grade, each with its evidence |
| T3 Teaching | What does research say helps, and when is a picture or a real object better? | A short test a tool must pass, with sources |
| T4 People | What would a teacher, parent, homeschooler or tutor do with it in the first minute? | One page per audience |
| T5 Structure | How are tools organized, linked to lessons, and built on shared parts? | Two or three full designs with costs, trade-offs and a pick |
| T6 Look and play | What makes one worth opening twice? | Drawn mock-ups of five tools across subjects, no code |
| T7 Challenge | A fresh reader argues against the pick | The final study, 10 pages or less, for Cory's decision |

Starting ideas to test, not rules: one strong tool per big idea that opens at different settings for different
lessons; a tool is earned by ideas that move, are hidden or need many tries with feedback; the fun comes from the idea
itself. **Nothing is built, removed or reshaped until Cory approves a design.**

### Phase 3, beside it: the site and sample packets

| Job | What |
|---|---|
| S1 | Link previews, search that understands grades and everyday words, and a "turn your phone" notice (S1 to S3). Rebuilding tools for phones waits for the study |
| S2 | Replace the 34 filler Sub Day sheets with finished worksheets (S5) |
| S3 | Sample packets for feedback: a few lesson pages matched to the reader's grade, a one-page overview, three quick questions. Ready for early January; Cory sends them |

### Phase 4: the second pool and regular work

1. Close every open landing and read from the push before starting anything new.
2. Write a one-page result: days written and green, first-read pass rate, tokens per green day, findings closed.
3. Cory decides the tool design. The first build is one tool of each kind, finished end to end, then a pause to look.
4. From 2026-12-26 Codex writes days under kit 21 and Claude reads them, lowest grade first.
5. Settle into a weekly rhythm: about half on days and reads, a quarter on tools once a design is approved, and a
   quarter on the site, fixes and feedback. Claude's reading speed sets how fast the lanes run.

**Measures:** green days, first-read pass rate, tokens per green day, open findings, and replies from real teachers.
Word counts are not a measure.

## If the push goes wrong

| Sign | Do |
|---|---|
| A pilot section fails its first read on a repeated fault | Fix the kit and run one more pilot before widening |
| Fewer than half of a course's sections pass their first read | Stop writing in that course and find the cause |
| More than three sections wait for a read in a course | Its writers become fixers until the line clears |
| The gate on main goes red | All landing stops until it is green |
| A job needs money, an outside message, a course made public, an account setting or a change to a standard | It waits for Cory |

## Where every review finding goes

| Findings | Where |
|---|---|
| T1 to T4, P3, S4, S7, A2 | J2, and settings that need the owner |
| T5 | Closed by the owner, 2026-12-21: no label |
| T6, T7, L5, L9 | J5 |
| L1, L7 | J1 |
| L2, L3, L4, P2 | J6 for new days, C1 and C2 for written ones |
| L6, L8 | later.csv L225: more reading for K to 2, more real evidence |
| P1 | J7 now, sample packets next, paid readers when there is a budget |
| P4, P5 | later.csv L226, after the study |
| D1 to D5, D7, D8, A4 | The working rules and measures above |
| D6, A5, A6, A7, A9 | later.csv L227: shorter rules, retired scripts, review files, faster deploys |
| A1, A3 | J3 and J1 |
| A8, S1 (rebuild), S8 | The tools study, then the first build |
| D9, D10, M1 to M6, other G items | Marketing opens for the tools the study picks; the rest is the owner's, kept off this repository |
| A10 | The owner's call |
