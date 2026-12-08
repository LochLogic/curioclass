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
