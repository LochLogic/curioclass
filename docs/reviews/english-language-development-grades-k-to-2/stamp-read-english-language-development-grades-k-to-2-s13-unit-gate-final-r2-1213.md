STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:13

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s13.md:61 (item 1) | SOFT | The change to "next to" is right: "next to" is taught on days 169 and 170 (unit 7, days.csv "on, under, next to"; also K day 12), and "beside" appears in no child-facing days.csv goal. The key holds: only pair 3 (triangle/pentagon) has a big five-sided shape inside a pair with a triangle. The layout is not given, though. If the four pairs are printed in one row, little shape first, the big pentagon in pair 1 sits next to the little triangle of pair 2. The old word "beside" had the same gap. | Proposed, not made: add "each pair in its own box" to the drawing direction. Pairs that read as pairs make the key unique on the page. |
| s13.md:17 | SOFT | The cut removed the field 2 sentence on how the check runs ("Each labels a fresh chart on 318 and reports ... on 317, 318 or 319"). Field 5 (lines 48 to 66) and field 7 still carry all of it, so nothing is lost. | None needed. |
| s13.md:29 | SOFT | The cut removed "Unit 9's choice with a reason returns on 307" from field 3. Line 15, field 4's 307 row and the day list still carry the unit 9 retrieval. | None needed. |

## Fixed and re-checked
None. No FIRM was found.

Re-checked:
- **Day minutes still add up.** Day 317 is 3+20+5+2 = 30. Day 318 is 5+2+20+3 = 30. Day 319 is 2+20+6+2 = 30. Day 320 is 3+(4×5)+5+2 = 30.
- **Visit length still adds up.** 10+30+30+30+10 = 110 s, which is 1 min 50 s. Ten visits take 18 min 20 s, inside the 20-minute block. The cut only removed the printed sum; the stated figures are unchanged.
- **The cut "while ..." clauses for 317, 318 and 319 in field 7 are still stated in field 5.** Field 5 has the pairs rehearsing (line 50), the others writing and then rehearsing on an old card (line 57), and finishing and self-checking (line 66). The days.csv 317 and 319 notes are still met.
- **The cut "Send the paper evidence to the next teacher"** is still covered by line 31 and line 87, which pass the record to grade 2. This matches the days.csv 320 note.
- **The cut "The unit has not been tried with children"** is still covered by line 3.
- **Nothing else changed.** No ids, codes, keys, owners, day-list rows or check_min-related lines changed.
- **Error A** now says "next to", which matches the item 1 clue.

## For the layer above
None.

## For the layers below
- **Section 13.1 and day 318.** Print the item 1 clue as "next to", not "beside". Draw the four pairs as separate pairs, for example each in its own box.

## Late leans
None of the flagged late leans fall in the changed lines. Unit 13 (g1-ma-inform) has no flagged lean.

## Checked / not checked
- **Checked:**
  - every hunk of the s13.md diff in context;
  - the unit 13 days.csv rows 299 to 320, especially the notes for 317 to 320;
  - the unit 13 rows of scope-and-sequence.md and frame.md;
  - where "next to" and "beside" are taught (s07.md, days.csv);
  - the minutes again on 317 to 320.
- **Parent diff:** empty.
- **unitplan.py check:** `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2` prints `PASS docs/courses/english-language-development-grades-k-to-2/s13.md`.
- **Word count:** not counted by hand beyond the script's pass.
- **Not checked:** the unchanged parts of the plan, which passed their earlier read.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:13": {"docs/courses/english-language-development-grades-k-to-2/s13.md": "b89b90a61b603f5a"}} -->
