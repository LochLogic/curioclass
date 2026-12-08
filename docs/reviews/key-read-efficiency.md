# Key-read efficiency log

Running notes (Lemay asked, 2026-12-08): why the blind key reads take many rounds even after prep fixes 1-3, and what
to change. One block per grade. Tokens are subagent tokens as the harness reports them, rounded.

## Social studies grade 1 (2026-12-08)

Rounds until the unit's key read passed (a round is one blind read of the unit's open items):

| Unit | Rounds | Notes |
|---|---|---|
| 1 | 4 | s01-E5 photo: scored from the caption (photo unreachable), then distractor cards the photo could support |
| 2 | 3 | |
| 3 | 6 | 8 items reopened in round 5 only because a shared packet line changed |
| 4 | 6 | |
| 5 | 6 | |
| 6 | 9 | 20 items reopened by shared-page edits twice; 3 fix-induced faults |
| 7 | 9 | late discovery that item 3 was never asked aloud |
| 8 | 7 | 20 items reopened by shared-page edits once |

From round 3 on (this log starts there), about 4.9M tokens: 22 blind read runs about 1.9M, 9 fixer runs about 0.9M,
11 page delta reads about 1.0M, and re-greening 24 unit and section plans after the key fixes about 1.1M (16 delta
reads, 1 full read). Rounds 1-2 and the section reads came before this log and are not counted.

### What the faults were (lead's classification, rounds 3-9)

- **Real faults found late (most of them).** A fresh reader each round reads cold and finds a different weak point
  on the same item. Most were real: keys missing a right answer, a step that scores more than the stem asks, a spoken
  ask that is never asked, a mark that gives away a spoken answer heard first.
- **Fix-induced (about 8).** A fix to one line broke another: a caption sentence that gave the E2 answer away when read
  aloud, a "shown with help" step for a strip that was not out yet, a per-child sheet list that left out three
  sheets, two tunes circled on one card pair, pictures to glue with no glue or cutting listed.
- **Setup and tooling (the biggest waste).** Before 2026-12-08 night, any edit to a day page, packet or card sheet
  reopened every item printed on it. One-line fixes sent 20 items back in units 6 and 8 and 8 in unit 3. Three
  reader runs also stopped on a refused grep, and one on a refused helper script.
- **A whole fault class found only in rounds 5-8.** On the assessment days of units 5 to 8, the item sheets children
  mark were printed once per class, so no child had their own sheet to mark. It took four days' worth of fixes and
  their delta reads. No prep check looked for it.
- **Taste.** After the round-3 lead review, few were left; they went to small faults.

### Changes made during grade 1

1. **Per-item stamps with a two-way delta read** (keyread.py `ctx`, approved by Lemay). An item's read rests on its own
   block, its key and the page's pictures. An edit elsewhere on the page waits for one delta read of the whole page,
   both ways: around-the-item text against every item, and an edited item against its page. Result: about 135 item-reads
   kept across 13 page settles in 11 delta-read runs. The delta reads still caught 8 real faults (6 on day 67, 1 on
   day 79, 1 older one on day 88), so the check has value beyond saving re-reads.
2. Small runs are batched: one reader agent does two or three units' runs one after the other (saves about 30K a run).
3. Briefs say: Read tool only, no grep, cat or ls; only the named commands. This stopped the refusals.

### Recommended next (for grade 2 onward)

1. **Prep check for per-child evidence.** Extend printday.py: every item scored from paper must print on a page the
   day's print line gives per child. It would have caught the units 5-8 class of faults before any read.
2. **Delta read each fix round before the blind reread.** Fixers' diffs go through the page delta read first
   (cheap, two-way). Most fix-induced faults would be caught there, not in another blind round.
3. **Re-green upper layers once, at the end.** Key fixes touch unit and section plans. Doing the plan delta reads once
   after the key loop (as here) is cheaper than after each round. Keep fixes in item rows and day pages where they
   can be.
4. **A short scoring checklist for readers**, built from grade 1's real faults: every right answer the key misses,
   steps that score more or less than the stem asks, a spoken ask that is never asked, an answer heard before the mark,
   a mark with no paper evidence, a teacher note read aloud. A fixed list should cut reader-to-reader variance.

## Social studies grade 2 (2026-12-08 night)

Rounds until the unit's key read passed. Round 1 read every item (`all`); later rounds read only unread items.

| Unit | Items | Rounds | Notes |
|---|---|---|---|
| 1 | 65 | 8 | E7/E9/E12 chain (Mercator choice carried into later lines) drew a new call each round; still incomplete on one open point: the 1855 Vermont imprint transcript needs a person in a browser (Commons 429, dealer 403 from the cloud; the PC refused the fetch) |
| 2 | 84 | 3 | |
| 3 | 73 | 3 | |
| 4 | 49 | 6 | 5 map items unsolved in round 1 (art described, not drawn; brief said "mark unsolved"); one lead call reversed at re-green (E9 history row, below) |
| 5 | 56 | 3 | 32 items unsolved in round 1: keyread held back 4 card pages whose lines ARE the answers children pick, and hid the answer strip because its file name held "answer" |
| 6 | 43 | 8 | E5/E6 (which record, which follow-up counts) and E14/E15 (one line earning two items) took 5 rounds |
| 7 | 47 | 4 | |

Tokens, all from subagent usage lines (round 1 included this time): about 6.5M in all. Blind reads about 2.5M
(7 full runs, then 24 small runs), fixers about 1.4M (8 runs), page delta reads about 1.6M (14 runs), and the
re-green of 26 plan nodes after the loop about 1.0M (8 runs; all delta, 14 FIRM plan fixes made in passing).
Grade 1's 4.9M counted rounds 3-9 only, so the two are not directly comparable; per item read, grade 2 ran about
1.5 blind reads per item against grade 1's roughly 2.

### What went better than grade 1

- **Prep caught the per-child sheet class.** printday.py ran before any read: no "item sheet printed per class"
  fault appeared in grade 2.
- **Delta read of each fix diff before the blind reread** (recommendation 2) caught about 30 fix-induced faults in the
  page reads (wrong item number in a key, at-home line that no longer fit, a strip that printed an answer, an error
  letter with no repair, a teacher step with no place to record). None of them reached a blind reader.
- **Re-green once at the end** (recommendation 3): 26 plan nodes in one pass, versus per-round in kindergarten.
- **Per-item stamps** kept most items read across page edits: across 14 delta runs, about 300 item-reads were kept
  and 3 items reopened.

### What still cost the most

1. **Reader variance on chained items.** Items that depend on an earlier answer (s01-E7 -> E9 -> E12; s06-E5/E6)
   drew a different, defensible objection from each fresh reader. Five of the last six rounds were these 3-5 items.
   From round 8 the job carried a "blocking bar" (a fault blocks only if the key marks right wrong or wrong right,
   the task can't be done from what is given, or something gives an answer away; overlap and edge cases are small).
   The next two reads passed. **Recommendation: put the blocking bar in every key-read job from round 1.**
2. **Setup faults found by readers, not prep** (about 40 item-reads wasted):
   - keyread held back pages where the answer is one of the printed choices. Fixed: a page may declare
     `<!-- keyread: choices <ids> -->`; the page is shown and reveal lists it for the reader to check.
   - A file named blank-answer-strip.md was refused as a key page. Renamed; worth a prep check on file names.
   - Grade 2 units 4-7 describe their art in words ("planned, not drawn"); the brief said to mark such items unsolved.
     Fixed in the job text (solve from the description; the art is checked when drawn).
   - My own job template carried a wrong unit number into `ctx settle` and a "keyread.py only" rule that blocked the
     brief's own ledger check. Both fixed.
3. **itemcopy replaced matching text in files that never name the item** (a unit 5 answer rewrote unit 2 cards).
   Fixed: it now replaces only in files that name the item (full id or short label) and lists the rest; it also
   locks items.csv so parallel fixers can't clobber each other.
4. **A lead call that aligned down.** In round 3 I dropped s04-E9's history row because a card said the teacher fills
   it; the unit plan above requires all four rows. The re-green read caught it and the item went back to four rows.
   Lesson: before a lead call changes what an item scores, check the unit plan's line for that item.

### Recommended next (grade 3 onward)

1. Blocking bar in every key-read job from round 1 (above).
2. Prep: run `keyread.py pack` dry for each unit before round 1 and look at the held-back list; any held page whose
   "answer" is a printed choice gets the `choices` declaration before readers start.
3. Prep: file names under courses/<c>/ must not match keyread's key-page pattern unless they are key pages.
4. Fixers: before changing what an item scores, quote the unit plan line for it in the change list.

## Social studies grade 3 (2026-12-08)

Rounds until each unit's key read passed: u1 2, u2 3, u3 2, u4 2, u5 3, u6 2, u7 4 (grade 2: 3 to 8). Round 1 read
all 498 items; 443 passed cold, with 16 blocking faults, 8 unsolved and 3 exposed.

Tokens (subagent, rounded): key loop about 2.7M (round 1 readers 1.2M, rereads 0.65M, 2 fixer rounds 0.5M, 2 page delta
reads of the fixes 0.37M); re-green after the loop about 0.95M (3 unit deltas, 1 full unit read, 12 section deltas, one
unit 7 page delta read). Before the loop, after the section reads: second layer-above pass, unit and scope re-reads,
the unit 4 day 88 fix and re-read, and day alignment, about 2.2M.

### What worked (keep)

- **Grade 2's recommendations 1 to 3.** The blocking bar in every job from round 1, a dry `pack` per unit before round 1
  (0 held pages in all 7 units), and no key-pattern file names. No round was lost to the tool or the setup.
- **Page delta read of each fix diff before the reread.** It caught 2 fix-induced faults (a stale E64 sample; a map
  description a fixer had hidden from readers) and its reports settled 8 `ctx` pages with no extra reads.
- **Lead calls written into the fix job,** each with the unit plan line quoted before a scoring change (grade 2's
  recommendation 4). No call was reversed.
- **Batching small rereads,** 2 or 3 units per agent: 4 agents for round 2 instead of 7.

### What still cost rounds

- **Real-record items** (unit 7 Packet E, a teacher's real local record; map A, a real map the project does not hold).
  Readers could not solve them until the job gave a labeled sample (`--directions`) and the page described the map
  in words. Write the sample directions file in round 1 for any item that scores a real record.
- **Teacher-only words in a child-facing heading** ("chosen by the teacher") made `pack` drop a whole packet section, so
  3 items went unsolved. Prep check: no child-facing heading contains teacher, key, answer or score.
- **Practice items printed on an exit ticket** (s04-P86i) are not check items to `keyread` unless their practice column
  says "Exit box". Prep check: every [[id]] on an exit-ticket line is a check item.
- **Layer-above "align down".** The first layer-above pass changed the day 88 test to a made-up town, so no item located
  a real nation's homeland any more; the unit re-read caught it and a fix and re-read followed (about 0.3M).
  Grade 2's lesson applies to layer-above fixers too: quote the days.csv goal before changing an item.

### Recommended next (grade 4 onward)

1. Prep adds the two checks above (headings, exit-ticket ids) and a directions file with samples for real-record items.
2. Layer-above fix jobs quote the days.csv goal and the unit plan line before changing what an item tests.

## Social studies grade 4 (2026-12-08)

Rounds until each unit's key read passed: u1 1, u3 1, u2 2, u7 3, u5 4, u6 4, u4 5 (grade 3: 2 to 4). Round 1 read all
453 items; 415 passed cold. Units 1 and 3 passed cold, a first.

Tokens (subagent, rounded): key loop about 2.7M (round 1 readers 0.8M, 4 reread rounds 0.95M, 4 fixer runs 0.6M, 2 page
delta reads 0.3M); re-green after the loop about 0.95M (18 plan nodes by delta, 2 passes; one restore fix, one ctx read,
two small rereads).

### What cost rounds this time

- **Setup faults readers found (about 40 item-reads):** a teacher-only page with no `audience: teacher` line was shown
  to a reader (3 items exposed); read-aloud source contexts lived only on a teacher page, so 14 items needed a directions
  file; a child's card named `exit-155-record.md` was refused as a teacher record; two exit cards that print their
  answer by design needed the `choices` note; a heading "teacher-held" cut a child page. All are mechanical: prep should
  catch them.
- **Keys scoring beyond the stem** was again the main real fault (X74-2, P2, E2-4, X100-1, P38b-I, E6-3), with labels
  or pictures that showed or hid an answer (pre-drawn bars on two grids, overlapping dot labels, unnamed dots).
- **A fixer aligned down again.** The round 1 fixer removed the choice from s02-E2b to stop a giveaway and edited the
  unit plan to match. The re-green unit read caught it against the days.csv goal and the choice went back, on a sheet
  collected first. Quoting the plan line was not enough, because the fixer changed the plan too.
- **One late find after a pass:** the round 4 reader noted pre-drawn bars on the day 78 grid outside its items; fixing
  it reopened 20 items (one reread, all passed).

### Recommended next (grade 5 onward, and the writing briefs)

1. Prep checks as scripts (being added to the gate): teacher-only text needs `audience: teacher`; no child file named
   like a record or key; no teacher words in child headings; exit-ticket ids are check items; held pages listed per unit.
2. Key fixers may not edit a unit or section plan; a needed plan change goes to the lead with the days.csv goal quoted.
3. Writers get the recurring-fault list (keys scoring only what the stem asks, one printed form per item, no answer in a
   label or picture, per-child sheets) so fewer of these are written in the first place.

## Social studies grade 5, units 1 to 3 (2026-12-08)

Scope (Lemay's choice): all 43 section plans read and fixed; key reads for units 1 to 3 only, since units 4 to 10 have
few or no day pages yet. The first grade written and read with keyprep in the gate from the start.

Rounds until each unit's key read passed: u1 2, u3 3, u2 7. Round 1 read 114 items; 103 passed cold. Unit 2's last four
rounds were one item (s02-Q1c); every other item passed by round 3.

Tokens (subagent, rounded): day alignment 0.25M; key loop about 1.4M (round 1 readers 0.45M, one fixer 0.2M, two page
delta reads 0.25M, six small reread rounds 0.5M); re-green after the loop 0.26M (9 plan nodes by delta, all pass).
About a third of grade 4's key loop for a third of its units, so the prep checks held the per-item cost.

### What cost rounds this time

- **Setup:** zero prep faults reached a reader (keyprep caught them before round 1). The only setup miss was read-aloud
  panels on a teacher page with no directions file (4 items unsolved in round 1).
- **Real faults in round 1:** map numbers that follow the printed name bank (two maps), meanings that repeat their
  own word, a key scoring a step the stem never asks (two), an exit printed on the back of the sheet that answers it
  (two). All are on the writer's fault list; the writing briefs now carry it, so units 4 to 10 should start cleaner.
- **One item, four rounds (s02-Q1c):** each fix exposed the next mismatch between a stem and its steps (a giveaway
  removed, then a step the stem never asked, then a too-narrow step, then a step the panel could not support). The
  lesson: when a stem is reworded, rewrite stem, answer, steps and sample together against the printed panel, not one
  field at a time.
- **Reader variance:** the reader brief still said "if you aren't sure, it is blocking", against the blocking bar in the
  job file. Folded into key-read.md now (with Read-tool-only, described art and the directions rule).

### Recommended next

1. Units 4 to 10 of grade 5: day writing first (DAY-WRITER rules 18 and 19), then keyprep, then key reads.
2. A fixer rewording an item rewrites its whole row at once and checks it against what is printed beside it.
