STATUS: PASS
Line: delta unit:media-arts-grades-6-to-8:5
RIPPLE: none

The change swaps the Library of Congress copy of *Falling Leaves* for the open public domain Wikimedia Commons file (hook, Works studied, day 65 shape row, sources, Day list). The day 65 Day list row now matches days.csv word for word. One stale count was left behind: "Not seen" still said "The two pages to be named above" when only the career account page is still to be named. That is a self-contradiction (FIRM), and I fixed it. PASS after the fix.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/media-arts-grades-6-to-8/s05.md:108 | FIRM | "The two pages to be named above", but line 106 now names only one page still to be named (the career account) | Now reads "The career account page to be named above;" |

Counts: 1 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 65 Day list row (goal, code MA:Re7.1.7a, kind, school day 163, note "an open public domain copy") matches days.csv word for word.
- Hook line 8, Works studied line 15, shape row 66 and sources line 106 all name the same open copy (the Commons file); no Library of Congress mention is left.
- The Commons file page URL is unchanged from the passing read; it was the rights check already.
Fixed and re-checked:
1. s05.md:108 "The two pages" became "The career account page". unitplan.py check: PASS.

<!-- read-hashes {"unit:media-arts-grades-6-to-8:5": {"docs/courses/media-arts-grades-6-to-8/s05.md": "01dabebad466e6de"}} -->
<!-- read-kind delta -->
