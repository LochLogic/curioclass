# Key read: social-studies-grade-1 unit 6, items s06-E3, s06-E11, s06-E12 (Claude, r7, 2026-12-08)

Run: social-studies-grade-1-u06-20261208-7. Recheck of named items, not a full read. Items: 3. Solved cold: 3. Unsolved: 0.
Reader: Claude (cloud agent). I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. Project files opened before reveal: the job file (/tmp/ss-sec/g1-keyN-u6.md), packet.md, answers.csv, and through
`keyread.py view`: u06-4/d067.md and u06-4/packet-day-67.md (for all three items), u06-3/cards-songs-day-65.md and
u06-3/d065.md (for s06-E12), u06-3/cards-motto-and-pledge-day-64.md and u06-3/d064.md (for s06-E11),
u06-1/pictures-street-views-and-cards.md (for s06-E3). The packet named no PNG pictures. AGENTS.md was read after reveal.

## Results

| Item | My answer | Key | Match |
|---|---|---|---|
| s06-E3 | no for A, no for B | no for both | yes |
| s06-E11 | freedom and fair treatment; no | same | yes |
| s06-E12 | token on America the Beautiful; amber waves of grain with America the Beautiful, our flag was still there with The Star-Spangled Banner; fields and land | same | yes |

No answer mismatches. reveal.md listed no withheld pages; packet-day-67 is the teacher's packet, and children get only
their own item sheets, so nothing children see is withheld.

## Faults

### Blocking

**s06-E12: the tune match has no kept evidence and no fallback.** Stage: page (u06-4/packet-day-67.md, item 5) and
data (the items.csv stem says "All scored from paper").
- The child puts a token on a title card, then the same is done for the second hum, then words cards are placed. A
  token is not a paper mark, and after the second hum both title cards can hold tokens, so the first choice is lost
  unless someone writes it down. The packet says only "the choice is recorded", not by whom or where, for 24 children.
  This can change a score.
- Day 65 (cards-songs-day-65.md) says the hum source, public-domain printed music, is "still to make", and gives a
  fallback (an adult who does not know a tune: record the tune match as not yet seen, not as a miss). Day 67 has no
  such line, so a teacher who cannot hum the tune would score every child as wrong.
- Suggested change, kept inside the item 5 paragraph so the text around it still reads the same: replace "each child
  puts a token on the title they hear, and the choice is recorded" with "each child circles the title they hear on
  their first title sheet; the second hum is marked on a second copy of the title cards." Add one sentence after it:
  "If the adult does not know a tune, read the words cards aloud instead and record the tune match as not yet seen,
  not as a miss, as on day 65." Change the stem's "put a token on the title you hear" to "circle the title you hear".
  The Item sheets paragraph then needs "two copies of the item 5 title cards" so it agrees with the item.

### Small

1. **s06-E12, title cards.** Stage: page. The packet does not say the title cards are read aloud as they are shown, or
   whether they keep day 65's picture clues (mountains; a flag). A first grader cannot read these titles. The general
   line "every source is read aloud" probably covers it, so I rate it small. Suggested change: in item 5, after
   "Title cards: ...", add "read aloud as they are shown, each with its day 65 picture clue" (or "with no picture
   clue", whichever the writer meant).
2. **s06-E11, recall not transfer.** Stage: section plan. The phrase "liberty and justice for all" and the meaning
   "freedom and fair treatment" are exactly the day 64 pair cards, so the item checks recall. The day goal allows this
   ("two from picture cards"), so it is small. No change needed unless the plan wants a fresh case.
3. **s06-E11, missing wrong row.** Stage: data. "Circles a flag" (the Pledge is said to the flag) is the most likely
   wrong pick and has no wrongs.csv row; only "a song" does. Suggested change: add a row "Circles a flag (the Pledge's
   object taken for what the phrase names)".

s06-E3: no faults. Each source is one street at one time (taught day 56), the key and wrong rows fit, and the yes and
no cards are on the item sheets.

## Not checked, errors, rules

- Full-read checks in step 6 (ledger reuse, source rows, held passages) were not run: this is a named-item recheck.
- I did not open items.csv or wrongs.csv beyond what reveal.md shows.
- No own errors. No rule broken that I know of. I edited nothing in courses/, data/ or scripts/.
