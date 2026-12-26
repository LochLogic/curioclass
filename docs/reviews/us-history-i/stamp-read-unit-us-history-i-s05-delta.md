STATUS: PASS
Line: delta unit:us-history-i:5

**What changed.** docs/courses/us-history-i/s05.md, two exit rows only. Day 79 (line 151): the unseen Pacific Railway Act section 3 question moves back into the exit, its answer is in the key, and error K joins N. Day 80 (line 152): the exit now asks for a detail from Rice's letter and from one of the day's sources, the kind of each, and one limit of the letter.

**Verdict.** No FIRM fault.

- Goal table (lines 183, 184): both rows agree.
- u05-2.md (E79, E80, Day 79, Day 80), days.csv (`shows` puts the 1862 acts on s05-X79), items.csv, wrongs.csv and handbacks.csv: all agree. The old day 79 row contradicted them by keeping the clause on the organizer.
- Print: d079.md and d080.md call s05-X79 and s05-X80, whose text is in items.csv. exit-79.md prints section 3 as Source I; sources-80.md prints Rice as Source F, folded until the exit.
- Errors: N (line 213) and K (line 210) mean what the row says. K's repair (line 134, day 80 small group) uses Sources E and H, both on the day 79 sheet.
- Law: the National Archives page (fetched through a summarizing tool) confirms section 3 grants odd-numbered alternate sections of public land, five per mile on each side, and section 2 covers extinguishing "the Indian titles". A grant by Congress is fairly read as federal power.
- Native nations: "land that named nations still held, not empty land" is careful and is supported on the student sheet by Source E, Source H and its gloss (Western Shoshone; Cheyenne and Arapaho, 1851 treaty). It fits the sensitivity note at line 281.
- Old wording: a search of s05.md, s06.md, frame.md, scope-and-sequence.md, the section plan and the day files found nothing that relied on it. Unit item 4 (line 79) still correctly calls the organizer practice.

| file:line | FIRM or SOFT | issue | fix |
|---|---|---|---|
| docs/courses/us-history-i/s05.md:151 | SOFT | "Whose land was it?" cannot be answered from section 3 alone, which says only "public land". The printed item sends students to Source H; the plan row does not. | Optional: add "using the Ruby Valley treaty and its gloss (Source H)". |
| docs/courses/us-history-i/s05.md:151 | SOFT | Error M (one battle ended the war) is in the item's wrongs and the hand-back but not in this row. | Optional: add M. |

RIPPLE: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:us-history-i:5": {"docs/courses/us-history-i/s05.md": "6e5bd5257c2d00fe"}} -->
