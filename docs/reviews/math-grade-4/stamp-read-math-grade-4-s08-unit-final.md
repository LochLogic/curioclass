STATUS: PASS
Line: unit math-grade-4 08 (trusted final read)

Read docs/courses/math-grade-4/s08.md in full (days 113 to 127) against the frame's unit 8 row and lines naming it, the scope and sequence's unit 8 section and check 3 line, the days.csv rows for days 113 to 127, and the progression rows m4-divide-multidigit, m4-multistep-problems and m4-area-perimeter-formulas. Day span, sections, kinds, goals, codes, assessed days, retrieval days, minutes and ledger counts match. Every worked number and key is correct. As found, the plan had one FIRM. Item 8 (fractional perimeter) sat on day 123, which is not an assessment day in days.csv. It had zero minutes on day 126, but day 126's days.csv note says to include that prompt there. Its revision also took five credited activity minutes on day 124. That broke the day 124 focus ledger in days.csv (40 activity minutes on 4.OA.A.3 and 4.NBT.B.4 to 6) and the plan's own rule that no assessment minutes earn major-work credit. Verdict as found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-4/s08.md:67, 71 | FIRM | contradicts days.csv and itself | Item 8 was given on day 123 (not an assess day) with "zero sitting minutes on day 126". Day 126's note says "include one short like-denominator fractional-perimeter prompt". The item's revision took five of day 124's credited activity minutes, against days.csv's day 124 ledger and the plan's "No assessment minutes earn major-work credit". | Moved item 8 into day 126 at 3 minutes. Item 5 went from 10 to 8 minutes and item 7 from 5 to 4, so the 4.MD.A.3 minutes still total 20 (8 + 5 + 4 + 3) and the 45 evidence minutes are unchanged (25 NBT, 20 MD). Removed the day 123/124 retention and revision sentences. |
| s08.md:55 | SOFT | wording | The critique is labeled "Item 2 critique" but asks about item 1. | Rename it "Item 1 critique". |
| s08.md:15 | SOFT | wording | The hook says "four trays" and then "each tray must hold four tiles". Read literally, that holds only 16 tiles, so the grouping meaning is unclear. | "What changes if we instead put four tiles on each tray: how many trays then?" |
| s08.md:119 | SOFT | tools | "Key on the screen" needs a projector, but field 8 says "None digital" and names no display. | Add "one projector, or a printed key" to field 8. |
| s08.md (whole) | SOFT | frame demand | Frame lines 67 to 68 ask the unit plan to list the people and places its problems show. Nothing is listed (the problems name no people). | Add "People and places: none named; a class and classroom materials." |
| s08.md:21 | SOFT | practices | Scope places MP1/MP3 on days 115, 122 and 125. The plan names only 115 and 125. | Name day 122's comparison of solutions as MP3. |
| s08.md:136 | SOFT | sources | The Progressions page citations (NBT 16; OA 29 to 30; GM 16 and 22) refer to standalone PDFs. The progression rows cite compiled pages (NBT 72, OA 45, GM 111 to 112). GM page 16 for error D could not be checked (fetch blocked). | Source to check: confirm the standalone GM page for error D. |
| s08.md:120 | SOFT | response | days.csv day 127 asks for at least 45 response minutes on 4.NBT.B.6 and 4.OA.A.3. The plan's groups run repairs in parallel, rectangles included, and do not show that count. | Add "Rectangle groups (D, E, F, H, L) use at most the 15 repair minutes." |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: no section plan (u08-*.md) exists yet. When it is written, give item 8 on day 126 within the 20 rectangle minutes, and keep day 123 and day 124 free of assessment minutes.

Checked:
- Days 113 to 127, sections 8.1 to 8.3, kind counts (7/1/5/1/1), goals and codes against days.csv and scope.
- Ledger: 625/720 = 86.8 percent (45 + 45 + 40 + 9 x 55). Day 125 is 25 + 20 + 5 + 5 + 5 = 60. Day 126 is 45 evidence minutes (25 NBT, 20 MD) + 10 + 5. Day 127 sums to 60.
- Every key: 7 x 26 + 45 = 227 = 6 x 37 + 5, so 38 boxes; 1,705 = 8 x 213 + 1; 3,587 = 7 x 512 + 3; 4,024 / 4 = 1,006; 86 x 24 = 2,064 and P = 220; 2,448 / 6 = 408; (190 - 126) / 2 = 32; 2 3/8 + 1 5/8 doubled = 8. Retrieval answers and every wrong-answer value checked.
- Limits: four-digit dividends, one-digit divisors, at most three steps, eighths allowed, no R notation, item 5 has no cue word.
- Exits and items: one ask each, new cases, taught before assessed.
- Tools and supplies (grid paper, area model, base-ten drawing), no calculator on checks, safety path.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s08.md line 67: item 8 moved to day 126 at 3 minutes; the day 123 activity-time sentence was replaced with "Items 5 to 8 share the 20 rectangle minutes."
2. s08.md line 63: item 5 cut from 10 to 8 minutes, item 7 from 5 to 4.
3. s08.md line 71: the item 8 retention and day 124 revision sentences were removed.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-4:8": {"docs/courses/math-grade-4/s08.md": "e82e48d3a20f7777"}} -->
