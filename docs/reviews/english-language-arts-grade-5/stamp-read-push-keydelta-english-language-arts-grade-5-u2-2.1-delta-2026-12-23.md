STATUS: PASS
RIPPLE: none
Nodes read: section:english-language-arts-grade-5:2.1

## What changed

- The section's latest passing stamp is data/plans/stamps.d/20261223T081633093782Z-427937.csv. I hashed all 14 section files against it. Thirteen match. Only courses/english-language-arts-grade-5/u02-1/record.md differs.
- That stamp's record.md hash (1b6077f626ab98fe) is the file as commit 08ecb5dfb5 left it. So the 08ecb5dfb5 edit ("in the steps in the section 2.9 opener") was read, and one sentence from aeb22b780f was not:
  "An empty day 80 cell takes the earlier mark named there, unless a date for pending work stands beside it."
- `stamp.py line` prints a longer diff because it counts from the last full read (2026-12-20): four card titles that lost "Private", and new wording in u02-1.md (keys 43, 44 and 47, tickets S42 to S47, Recall lines). Those texts match the files in the latest passing stamp, so I did not judge them again.
- docs/courses/english-language-arts-grade-5/u02-1.md and days 42 to 46 are unchanged since their latest passing stamps.
- The parent plan, s02.md, moved in three commits after the version named in that stamp: 5db8856392 (the day 54 row of the day table), aeb22b780f and 0db7d2e0e2 (when day 77 work is marked, and minutes per closing portfolio). None of it concerns days 42 to 47. The unit plan needs its own read; I did not give it one.

## What I checked

- Record page against the section plan and days 42 to 46: every X, S and P45 component on those days has its cell. The 2, 1, 0 scale and "leave missing evidence pending" agree with the Tomorrow part of each day. Day 45's six diagnostic cells are there.
- Use on days 42 to 46: the new sentence is in the last list, "Feedback for saved work", and names day 80 cells only. It does not touch the daily rows.
- Section 2.9 opener: true. It says the listed closing marks take the earlier marks beside them, "Leave their day 80 cells empty", and "Leave the closing mark open, with a date beside it, if the work is still due." Its table names the earlier marks.
- Day 80: true. It sends the teacher to opener step 1 and says the opener spreads the rest to day 92. Days 77 to 79 put their first marks on the record, as the opener needs.
- Would a teacher know what to do: yes, with the opener open, which the sentence before it names.
- No answer is in view. This is a teacher record.

## Findings

No firm fault. Two small points, both in record.md, neither blocking:

1. SOFT. One date line serves up to six day 80 cells, so "beside it" does not show which cell is pending.
   Old: "unless a date for pending work stands beside it."
   New: "unless the date line names it as pending."
2. SOFT. The top of the page says "Leave a cell blank when evidence is pending." On day 80 a blank cell can also mean the earlier mark stands. The new sentence settles it, but only at the foot of the page.
   Old: "Leave a cell blank when evidence is pending."
   New: "Leave a cell blank when evidence is pending. Day 80 cells have their own rule at the end of this record."

Not checked: day 47, the gate, and the rest of section 2.9.

<!-- read-kind delta -->
<!-- read-hashes {"section:english-language-arts-grade-5:2.1": {"courses/english-language-arts-grade-5/u02-1/dictation-45.md": "36c71fb7de698e9e", "courses/english-language-arts-grade-5/u02-1/family.md": "038cd43e4c52df3b", "courses/english-language-arts-grade-5/u02-1/forest-feeding-links.md": "1f344a318a05a2af", "courses/english-language-arts-grade-5/u02-1/forest-layers.md": "0eaf812b0671cd77", "courses/english-language-arts-grade-5/u02-1/opener.md": "f56ccb9f18673a4c", "courses/english-language-arts-grade-5/u02-1/record.md": "818b887f12f00bba", "courses/english-language-arts-grade-5/u02-1/sentence-card-45-reserve.md": "19a2e6586d374c24", "courses/english-language-arts-grade-5/u02-1/sentence-card-45.md": "28c426954377cdbf", "courses/english-language-arts-grade-5/u02-1/source-notes.md": "20412a00fcd158a7", "courses/english-language-arts-grade-5/u02-1/visit-record.md": "c88626802dbe5790", "courses/english-language-arts-grade-5/u02-1/word-card-45-reserve.md": "b0a87b862582d284", "courses/english-language-arts-grade-5/u02-1/word-card-45.md": "5ddc877e966b221a", "courses/english-language-arts-grade-5/u02-1/word-strategy-45.md": "febbbfb3de8100eb", "docs/courses/english-language-arts-grade-5/u02-1.md": "254271af1a6d63dd"}} -->
