# Answer key read: library-and-research-skills-grade-1 unit C, one item

Date 2026-12-23. Reader: Claude (Opus 5.6). Run `library-and-research-skills-grade-1-uc-20261223-1`.

Result: FAIL for sC-X29b. 1 solved cold, 0 exposed, 0 unsolved. 1 blocking.

## Finding

**Blocking, sC-X29b.** The task is "Which page starts the part called Paths?" My answer is **16**. The In the Park list on side 2 of u04-1/d029.md prints Swings 4, Pond 9, Paths 16. The key accepts only 22 and calls 23 a slip to the Pond line. Neither number is on the page, so a child who reads the right line is marked wrong. The question itself is clear and fits grade 1. The key read of 2026-12-20 found the same fault, and it is still there.

## Fix

Change the key to match the page. The printed list stays as it is.

- data/plans/library-and-research-skills-grade-1/items.csv, sC-X29b: answer `16.`; steps `Read Paths aloud. Accept a point to 16 on its line. A point to 9 follows Pond instead.`; samples `16 | 9`.
- data/plans/library-and-research-skills-grade-1/wrongs.csv, sC-X29b: wrong answer `9` in place of `23`, still error G.
- data/plans/library-and-research-skills-grade-1/sources.csv, row 29A: `Swings 4 / Pond 9 / Paths 16`.

The other way is the one the last report chose: print Swings 21, Paths 22, Pond 23 on the day 29 page and leave the key alone. It works too, but it changes a page that sC-X29a and other day 29 questions also use, so they would need a new read. Its reason was that 16 is also the last number on a day 12 list. That is a small overlap in a different list.

After either fix, sC-X29b needs a new blind read by a new reader.

## Exposure

None. Before reveal I read the packet, the start of scripts/keyread.py and some of its code, file names under docs/reviews, three recent commit titles, and these pages through `view`: u04-1 guide.md, search.md and d029.md (student side only). No answers were in any of these. After reveal I opened the full day 29 page, its data rows and the last key report.

## Not checked

The other questions in unit C, live timing, and the printed page size.
