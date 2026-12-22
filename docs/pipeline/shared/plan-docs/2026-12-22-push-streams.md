# Push streams, from 2026-12-22 13:00 MST

Who does what in the Claude-only push. It carries out the [forward plan](2026-12-22-forward-plan.md) and its
[job briefs](2026-12-22-job-briefs.md); where a brief differs from this page, this page is newer. Lemay, 2026-12-22: open up
fully, split the work into sessions, and give every token a purpose. Later the same day: use the pool well by the
reset instead of quickly, and clear the answer keys before new units (rule 12).

## The streams

One session each. A stream owns its courses and files; nobody else edits them.

| Stream | Owns | First | Then |
|---|---|---|---|
| landing | Pull requests, the library and PE lanes | Library, then PE | Lands every other stream's ready branch |
| site | J1, J5, J2; `lesson.py`, `front_office*.py`, `build_site.py` | Finish J1, then J5 | J2, then S1 and S2 |
| checks | J3 and J7; `gate.py`, `plan.py`, `rows.py`, the lane runner | The open items of backlog B | The planted-fault test (J7) |
| science | Science courses | Science 7 section 3.2, the Sonnet test | Rest of science 7; science 4 key fixes; L104, L180, L231, L233 |
| social | Social studies courses | World geography tests (L234), then section 5.4 | Social studies 4 keys; new world geography days; L181, L184 to L188, L210, L230, L232 |
| math | Math courses, except grade 2 unit 1 (held, L213) | Close grade 3 and grade 2 section 6.5 | Failing key reads of grades 2 and 3; math 4 plans, then days; L163, L191, L192, L229 |
| ela | ELA courses | Rewrite items so PR 1652 can land (L224) | Grade 5 unit 4 marking redesign; ELA 6 pilot; L169, L230, L233 |
| side | Computer science, health, PE after it lands, SEL, ELD, CTE, library after it lands | ELD re-checks (L222), CS kindergarten keys | Sample reads (L220); held sections (L221); L201, L202, L205, L209 |
| tools | `docs/pipeline/shared/tools-study-2026-12/` only | T1 and T3 together | T2 and T4, T5, T6, T7; no building |

The lead (Lemay's own session) owns AGENTS.md, HANDOFF.md, later.csv, the decision log, signed final reads for chain subjects,
and questions for Lemay.

## Rules for every stream

1. **Start** from your own worktree. Fetch, then merge `origin/main` and, until it lands, `origin/claude/curriculum-regreen-2026-12-22`.
   Push your branch at once. A unit's claim branch keeps its name: `git push origin HEAD:unit/<course>-uNN`.
2. **Who writes.** Opus 5.6 writes days until `S:/CurioClass/_scratch/push-2026-12-22/SONNET-VERDICT.md` exists; the science
   stream writes it. After that, follow it. Opus 5.6 does all final reads, unit plans, sensitive history and hard calls.
   Haiku 5.5 or a script does copying and filing. The final reader is never the writer and is not told who wrote.
3. **Use subagents, up to four at once,** one section or one unit each, never two on the same file. Give each the files to read
   and what done looks like, not a retelling. Subagents never run git.
4. **No course holds more than three written sections waiting for a read.** At three, writers become readers and fixers.
5. **Spend with purpose.** A script before an agent. A delta read before a full read when the rules allow it. Never read a file
   twice for the same question. Stop a job that fails the same step three times and move to the next one.
6. **Save small.** Commit and push after each section or finished job. Keep a short note, newest first, in
   `S:/CurioClass/_scratch/push-2026-12-22/state/<stream>.md`: done, running, next step, questions.
7. **Landing goes through one door.** GitHub cannot merge the shared read log by itself, so two open pull requests block each
   other. Do not open one. When a piece is ready (course gate shows no new failure, reads filed), write
   `ready/<stream>-<piece>.md` in the same folder: branch, commit, gate result, later.csv rows it closes. The landing stream
   merges ready branches into one pull request at a time.
8. **Chain subjects** (outside math, science, ELA and social studies): put the finished final-read report in `ready/` with its line.
   The lead files it, because only the signing worktree may.
9. **Pace.** Check usage (`get_usage`) after each large job. Past 90 percent of the weekly pool start nothing new; finish, push
   and write the state note. Do not start new pages just to use tokens. When your list is empty, say so and end; do not invent work.
10. **Not yours to do:** building or reshaping a tool, making a course public, sending anything outside, spending, account settings,
    changing a standard or a progression row, the pages of math grade 2 unit 1, lowering a check, restarting a Codex lane.
    Write such a need in your state note and go on.
11. **One gate at a time per stream, through the shared queue** (three slots for the whole PC, which was full at 13:35):
    `python -X utf8 S:/CurioClass/_scratch/push-2026-12-22/gate_slot.py python -X utf8 scripts/gate.py --course <course>`. Run it in the
    background, since waiting counts against a timeout. Use it for full builds too. While fixing, run the narrow check; run the
    course gate once, when the piece is done.

12. **Keys before new units** (AGENTS.md). Finish the units you have started, then bring your written units to a key pass,
    lowest grade first. Start from the open reports, fix at the cause, then a blind reread of the open and changed items
    only; a unit never read gets a full blind read. A key reader has never seen the answers. State notes give the count
    (`scripts/keyread.py count <course>`) before and after.

| Stream | Its answer keys, in order |
|---|---|
| math | Grade 2 units 3, 5, 6, 7, 8, 9 (unit 1 is held); grade 3; grade 4 as its units finish; algebra II unit 1 |
| ela | Kindergarten to grade 3; grade 4 unit 1; grade 6 units it has started; grade 11 unit 1 |
| science | Kindergarten, grades 1, 3, 5, 6; grade 7 as its units finish |
| social | Kindergarten unit 4; grade 4 units 1, 2, 4; grade 5; World Geography I; US history I unit 5; world history I unit 3 |
| side | Health and SEL K to 2 after their exit fixes; ELD K to 2 (L236); library K to 2 (L237) |
| checks | Computer science grades 1 and 2; PE K to 2; career exploration 6 to 8; career pathways unit 1 (moved from side) |
| arts | None yet: it goes on with its unit plans |

## What stays parked from later.csv

- **Waits for Lemay or an outside person:** L15, L18, L48, L70, L77, L89, L92, L93, L108, L204, L207, L213, L228.
- **Waits for the tools study:** L39, L111, L114, L120, L131, L148, L152, L212, L226. The study reads them as evidence.
- **Waits for the end of the curriculum:** L211 (every picture), L54, L60, L117, L199, L203.
- **Second pool:** L225 (more reading in K to 2), L227 (trim the production system).
- **Done as each course is next touched:** the rest, by the stream that owns the course.
