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

## Grade 2

(to fill in as it runs)
