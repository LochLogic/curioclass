STATUS: PASS
Line: section math-grade-1 3.4

Read cold: the section plan docs/courses/math-grade-1/u03-4.md in full and its eleven pieces (opener, p54-slip, p55-slip, make-ten-slip, exit-54, exit-55, exit-56, key-exits, train-story-cards, three-group-sheet, split-and-trace, matching-cards), against s03.md, days.csv rows 54 to 57, the items, wrongs, errors and materials rows the section uses, DEFAULTS.md and the AGENTS.md read rules. Standards, kinds (application 1, understanding 2, check 1), item ownership, keys, error letters, safety and supplies agree with the unit plan and data, and every number and picture on the pieces is right. As found the plan failed: field 6 and field 4 still carried cases that items.csv and the days had replaced (day 55 model and Two ways triples, the day 56 split 6 + 5, the field 4 retries), so the plan contradicted its data and its own pieces (the Split and trace sheet prints 7 + 4). Fixed in the plan; the section now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-4.md:87, 89 | FIRM | content | Day 55 plan block names model 1 + 4 + 9 and Two ways 7 + 5 + 3, 2 + 9 + 8, 6 + 1 + 9; items.csv has s03-K55-1 3 + 9 + 7 and s03-P55-1..3 7 + 6 + 3, 2 + 9 + 8, 9 + 2 + 1 (its notes say "The plan named 7 + 5 + 3"), and d055 follows the data. | Model line now "3 + 9 + 7: slide the 3 next to the 7, bracket it, (3 + 7) + 9 = 19; ... still 19"; Two ways now "7 + 6 + 3, 2 + 9 + 8, 9 + 2 + 1". |
| docs/courses/math-grade-1/u03-4.md:42, 104, 105 | FIRM | content | Plan names split practice 6 + 5 (E56 shape, day 56 Split and trace, Compare "two records of 6 + 5"); items.csv s03-P56-2 is 7 + 4, the Split and trace sheet prints 7 + 4 and d056 compares 7 + 4. | 6 + 5 replaced by 7 + 4 in all three; Compare now "Two records of 7 + 4: three move from the four to the seven (10 + 1), or six move from the seven to the four (4 + 6 + 1 = 10 + 1)." |
| docs/courses/math-grade-1/u03-4.md:48, 51 | FIRM | content | Field 4 D and M repairs retry on 9 + 5 + 1 and 1 + 3 + 9, both day 54 practice cases, not the fresh triple errors.csv asks for; the day 55 retry in data is s03-P55r-1, 3 + 4 + 7. | Both rows now "retry on 3 + 4 + 7". |
| courses/math-grade-1/u03-4/matching-cards.md:11 | SOFT | other | Six of the eight cards equal 10 (two of them both "7 + 3"), so "find two cards that show the same amount" has many right pairings; harmless, as d057 builds each named pair. | None needed; optionally print the pairs side by side as the item rows read them. |
| courses/math-grade-1/u03-4/exit-56.md:11 | SOFT | other | Item s03-X56 figure says "a double frame"; the slip prints one filled frame and seven loose dots (no empty second frame, unlike make-ten-slip.md). Task still works. | None; picture unchanged (not FIRM). |
| courses/math-grade-1/u03-4/key-exits.md:59 | SOFT | other | E56 shape copy says split practice uses 6 + 5; it is a word-for-word copy of the items.csv row, which is stale (see data fixes). | Regenerate from data once s03-X56 is fixed. |
| daycheck NOTE on day 57 | SOFT | mechanical | NOTE says the plan's day 57 block names 20; that 20 is "20 assessment minutes", from days.csv. False positive. | None. |

Counts: 3 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s03-X56, column steps: "Split practice uses 8 + 3, 6 + 5, 9 + 8 and 2 + 9; no practice uses 9 + 7 or prints 10 + □." -> "Split practice uses 8 + 3, 7 + 4, 9 + 8 and 2 + 9; no practice uses 9 + 7 or prints 10 + □." (s03-P56-2 is 7 + 4). Then regenerate key-exits.md line 59.
- Optional: items.csv s03-P55-1 and s03-P55-3 steps, drop "The plan named 7 + 5 + 3" / "The plan named 6 + 1 + 9" now that the plan matches.
For the layer above:
- s03.md field 5, 1.OA.C.6 row: M2 "mark a picture and write equations making a ten for 9 + 6", and 1.OA.B.3 row: P54 "explain 5 + 4 = 9", P55 "show the groups and record it". Items s03-M2, s03-P54, s03-P55 ask only "Write the number" (keys mention the equation). Either the unit plan says "write the total; the move may be drawn" or the items add the equation ask (a second item, per DEFAULTS "three asks are three items"). SOFT.
- s03.md exits table (lines 223 to 225) differs from items: day 54 asks a written equation (8 + 2) + 3, day 55 "mark why the total stays the same", day 56 "record the new expression" 10 + 6 = 16; items X54a/b, X55, X56 ask circle-and-total, draw-into-boxes, and the box in 10 + □. Align the table to items.csv. SOFT.
- s03.md field 5 T53 rows say "revise day 54 for two minutes"; s03.md day table line 267 and days.csv day 54 give T53 revision 4 minutes. Change "two minutes" to "four minutes". SOFT.
For the layers below:
- d054: M1 ran 15 children at 70 seconds (17.5 minutes) in a 15-minute part, borrowing from Train stories and Synthesis (FIRM, fixed in the day).
- d056: "Ten counters per child" could not build the 9 + 5 model or 9 + 8 (FIRM, fixed in the day).
- d055: "paper clips" in Subtraction order beside "clips cut from card" in materials (FIRM safety, fixed in the day).
Checked / not checked:
- Checked: every plan field against s03.md and days.csv; every item copy in field 3 against items.csv and wrongs.csv; error letters C, D, E, M against errors.csv; materials rows for every piece; every number and picture on all eleven pieces; no key on a child's page; rule 4 cases across section practice and exits.
- Not checked: base text (not reachable); other sections' pieces beyond the M1 and T53 protocol the days lean on; days 41 and 42 only by item stem for the "familiar cases" claim (6 + 4, 2 + 2 and 4 + 0 are day 42 cases; 1 + 9, 3 + 7 day 41).
The read found 3 FIRM. Fixed and re-checked:
1. u03-4.md lines 87 and 89: day 55 model and Two ways cases set to the items.csv cases.
2. u03-4.md lines 42, 104 and 105: 6 + 5 replaced by 7 + 4, Compare equations rewritten and checked (4 + 6 + 1 = 11 = 10 + 1).
3. u03-4.md lines 48 and 51: retries set to 3 + 4 + 7 (s03-P55r-1).
daycheck.py after fixes: clean (no FAIL; the day 57 NOTE remains, a false positive).

<!-- read-hashes {"section:math-grade-1:3.4": {"courses/math-grade-1/u03-4/exit-54.md": "23ece9db5649601d", "courses/math-grade-1/u03-4/exit-55.md": "76ca8591d11dad55", "courses/math-grade-1/u03-4/exit-56.md": "4947116cec56a5eb", "courses/math-grade-1/u03-4/key-exits.md": "6415b275cddd557e", "courses/math-grade-1/u03-4/make-ten-slip.md": "1e4f6839de8748f4", "courses/math-grade-1/u03-4/matching-cards.md": "4f21823fb85169d2", "courses/math-grade-1/u03-4/opener.md": "b9372c5a72ffbe44", "courses/math-grade-1/u03-4/p54-slip.md": "e45836ded655feee", "courses/math-grade-1/u03-4/p55-slip.md": "3da79cf0a0e8085f", "courses/math-grade-1/u03-4/split-and-trace.md": "4084dade15138e26", "courses/math-grade-1/u03-4/three-group-sheet.md": "d8b3b9c1b3f0b601", "courses/math-grade-1/u03-4/train-story-cards.md": "a6f93e19738e01fd", "docs/courses/math-grade-1/u03-4.md": "16d9ff0b4abb6a4c"}} -->
