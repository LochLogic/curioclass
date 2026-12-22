# Final reads: how Claude turns a layer green

Only Claude turns a layer green (AGENTS.md, "Reads and stamps"). This page is how the final reads of 2026-12-03 to
12-08 ran (every progression, frame, scope and sequence and core unit plan), so the next layer runs the same way.

## The job

- **One fresh agent per course** for frames and scopes, **per two to four units** of one course for unit plans, in a
  Claude session in the cloud or on the PC; either is fine (Cory, 2026-12-16). The gate trusts only Claude's signed
  commits: a cloud session signs on its own, and on the PC work and commit in `S:\CurioClass\_work\claude` (it signs
  with the PC key in data/trust/allowed_signers; check with `chain.py trust --base origin/main`). Fetch main right before launching: a fix that lands
  mid-read makes the read stale.
- **The brief** is one template per layer and subject family, kept in [shared/curriculum/](shared/curriculum/)
  (`docs/pipeline/shared/curriculum/<subject>-<layer>-reads/BRIEF.md`; placeholders such as `{course}`, `{units}`, `{rows}`, `{rubric}`).
  Every brief carries: read cold (no reviews, earlier reports, docs/pipeline/shared/ or git history); the layer read and the
  green layers above it, which are never edited; layers align up ("For the layer above", "For the layers below");
  the FIRM list (AGENTS.md, "What a read fails on") with at most about eight SOFTs; fix every FIRM in the layer's own
  home only, the smallest change; then the output shape below.
- **Output:** `STATUS: PASS` or `STATUS: FAIL` on line 1, the line read, a findings table (file:line, FIRM or SOFT,
  what is wrong, the exact fix), "For the layer above", "For the layers below", what was checked and not, and a "fixed
  and re-checked" list. The lead adds the read-hashes footer at the very end.

## Filing

- Footers come from `stamp.py line "<line>"` (`frame <c>`, `unit <c> <n>`, `delta <node>`). A chain scope's node
  covers scope-and-sequence.md and days.csv: build its footer over both.
- Stage reports under a scratch name such as `/tmp/x/<c>-frame-final.md`, never `stamp-read-*`: `stamp.py accept`
  copies the report to `docs/reviews/<c>/stamp-read-<name>`.
- Never hand-edit a stamp hash: file a delta read on the new hash instead. A progression row cannot be the first or
  only node of a delta report: file a progression-only change as a full read.
- **In a chain subject** `accept --final` refuses text no contributor read passed. When the final reader fixes FIRMs:
  file the final read as FAIL on the contributor's hashes (`--final`), file the same read as a non-final PASS on the
  new text ("Claude (final-read fix pass)"), then a short `--final` re-check of the diff. `chain.py trust` passes only
  once the signed commit is pushed.
- stamps.csv merges by union (.gitattributes). A branch carrying an older header unions the whole old file in and
  the gate's append-only check fails: rebuild it as main's file plus only the new rows. Batch reads into one pull
  request; to land several contributors' read PRs, merge their heads into one lead branch and open one pull request.
- Per-read stamp files (2026-12-10, Lemay): once `data/plans/stamps.d/` exists, each `stamp.py` record writes its own
  file there (UTC time and a random tag in the name) and stamps.csv stops growing, so read PRs no longer conflict on
  its last line. Readers take stamps.csv first, then stamps.d by name; `chain.py trust` blames each file. Runners must
  commit `data/plans/stamps.d/*.csv` with stamps.csv. Until the folder exists, records append to stamps.csv as before.
- A layer-above fix that changes a scope (ss) reopens every unit below it: file a parent-change delta per unit (fix
  pass, then `--final`) in the same PR, or the course drops from green when it merges.

## Sections and days (math kindergarten, 2026-12-13)

One fresh agent reads a section's plan, its pieces and its days together, so the unit plan and data are read once
for both layers; a section of more than about 8 days gets two readers who split the days. The brief is
`docs/pipeline/shared/curriculum/math-k-section-day-reads/BRIEF.md` (slots `{sec}`, `{uu}`, `{m}`, `{days}`).
What it carries beyond the frame and scope briefs:

- **Mechanical first.** The reader runs a per-section check (lesson.py's day and piece checks, printday and keyprep
  lines for the section) before and after its fixes; every FAIL line is a fault to fix. This is what turns the
  pages that do not build (math K: 18 of 160) into fixed days.
- **One adult, about 30 children, the course's minutes.** The reader does the arithmetic for every part: turns times
  seconds plus set-up, hand-out and transitions; one teacher cannot hear two children at once or lead a group while
  conferencing unless the rest have named work; materials one teacher can set out in the time. This was the most
  common FIRM.
- **No CSV edits by readers.** Readers working side by side fix only their own section's files and list "Data fixes
  for the lead"; the lead applies them (one data-fix agent per unit when there are many) and checks `plan.py check`
  and `plan.py tables` change nothing above.
- **Keys are left to the blind key read.** The reader checks a key only where it looks wrong.
- **A reader's fix that games a check is reverted.** Example: padding a day's At home minutes to pass a rule the
  course's DEFAULTS.md overrules; the fix went to lesson.py instead.
- Two reports per agent (section, days). The lead adds footers from `stamp.py line "section <c> N.M"` and
  `stamp.py line "days <c> a-b"` and files both with `stamp.py accept --reader "Claude final read"` (core subjects are
  not chain courses: no `--final`). A lead data fix that closes a report's last FIRM is appended to the report as a
  lead note before filing.

Then the key loop per unit (COURSE-RUN.md stage 5) on the read pages. In kindergarten most checks are spoken, so a
**directions file comes first**: a separate agent (not the reader) writes `_scratch/keyread/directions-<c>-uNN.md`
with the teacher's read-aloud words and a made-up "Sample for checking keys only" for items that score records,
never an answer; `keyread.py draw <c> <n> --directions <file>` before the reader. Units read without one left 2 to 9
spoken items unsolved. Key fixes get a page delta read (filed as delta reads of the section and day nodes they
touch, `stamp.py line "delta <node>"`), then a blind reread of `keyread.unread()`; a page changed around read items
is settled with `keyread.py ctx settle`. Unit plan drift the reads list goes to one open-items report for the layer
above, not into the run.

Cost (math K): about 45K tokens a day all in for the section and day reads (130K to 270K an agent), about 0.3M a
unit for the key loop with directions, about 11M for the course.

## Lane runs and re-greens (2026-12-13 to 12-15)

Briefs and filing scripts from these runs are in docs/pipeline/shared/curriculum/retrofit-reads/ (README.md
first) and docs/pipeline/shared/curriculum/regreen-reads/.

- **Why green nodes drop after a lane run.** `coursegen.py` plan-fix and cleanup jobs edit green unit plans by design;
  DATA and DAY jobs fill days.csv cells; a lane files a Codex contributor re-read after a Claude final. Scope stamps
  hash only the upper columns of days.csv (`stamp.LOWER_COLS` holds every written-day column), so a DATA job alone no
  longer reopens a scope.
- **Re-green with two cold agents:** a delta read (`stamp.py line "delta <node>"`; `chain.delta_base` picks the base)
  filed as a non-final fix pass, then an independent cold final delta read filed `--final`. `--final` needs a prior
  passing non-final read of the same text. A scripted or templated "final re-check" is refused by the auto-mode
  check as rubber-stamping: always use a fresh agent. `chain.py regreen <node>` covers a change that is only
  mechanical.
- **Re-greening a lane's work without touching the lane branch:** a worktree at the lane branch with main merged in,
  read and file there, then cherry-pick only the stamp and report files onto a branch off main; the lane sees the
  node green at its next pull.
- **Retrofit reads:** one reader per two units reads each section plan, its pieces and its days, with the engine
  invariants in substance and the one-adult arithmetic; file with `stamp.py line "section <c> N.M"` and
  `"days <c> a-b"`. Common retrofit faults went back into the kit (pieces too, every child shows the exit in K to 2,
  real warm-up retrieval).
- **RIPPLE:** a delta with `RIPPLE: yes` reopens every node below. Use `RIPPLE: none` when the same change re-read the
  lower layers.
- **The lock and lane PRs:** a pull request may carry a unit, its sections and its days when it turns each layer
  green with its own new final read (PR #1646), or when a final read for the head text is already on main (PR
  #1660).
- Run `unitplan.py check` before pushing unit plan edits (a 1,600-word cap); a fix that moves a unit past 15 percent
  drift needs two cold full reads.

## Cost and common faults (2026-12-03 to 12-08, subagent tokens)

| Layer | Tokens per read | Faults found most |
|---|---|---|
| Frame | 100K to 150K (K-8), 130K to 230K (high school) | timing overflows, self-contradictions, wrong dates and facts about named works, wrong citations |
| Scope and sequence | 110K to 255K | frame-versus-scope counts, day-level options missing, readiness checks the frame does not place |
| Unit plan | 55K to 160K a unit | day list drifted from days.csv (copy word for word), items owned by the wrong section, end tests not fitting the minutes, invented readiness checks |

Codex frame rounds (at most three) did not replace the final read: it still failed 5 of 15 math frames on hard
faults. Scope reads often surface frame slips: fix them with a short delta read of the frame, filed as
`-frame-final-r2`.

Day reads were tested on planted faults (2026-12-22): Opus 5.6 marked 58 of 60 FIRM; on the same 35 faults, Sonnet 5.6
marked 32 and Opus 34. What each missed is in
[planted-fault-test-2026-12-22.md](../reviews/planted-fault-test-2026-12-22.md); the briefs carry a line for it.

## Gotchas

- `pip install -r requirements.txt` first: the gate needs `markdown`.
- A days.csv edit quoted by a day's `shows` field, or adding a code to a day whose unit plan has no item for it, trips
  the gate: revert it and log it for the lower layer.
- ELA's progression node is `prog english-language-arts <grade>`, never `prog ela`.
- Signed-off days hit by a layer-above fix follow the ripple rule in DESK-ANSWERS (2026-12-06): check each flagged
  day against its new row, restamp the matches, fix small things in the day file, file the rest red.
- Merge final-read pull requests with a merge commit, never squash: `chain.py trust` blames each stamp row to its
  signed commit, and a squash loses it.
- The core electives (precalculus, calculus, statistics, earth and space, environmental science, psychology) are not
  chain courses, so `chain.py queue --final` never lists them: find units whose latest stamp is a Codex pass and file
  the Claude read without `--final`.
