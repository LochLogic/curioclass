STATUS: PASS
Line: section math-grade-1 2.5

I read the section plan docs/courses/math-grade-1/u02-5.md in full and its six pieces (opener, data-cards, exit-37, exit-38, key-exits, story-explanation-notes). I judged them against s02.md, the days.csv rows for days 37 to 39, the items.csv, wrongs.csv and errors.csv rows they use, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md and the math lens. As found, the plan and pieces agree with the unit plan and data on the days, kinds, goals, codes, exit items, owned items (O, Q, N, S assembled on day 39) and minutes. Every number checks out: Q34 true, true, true, false, true, false; N35 12, 7, 7, 9, 6, 9; S25, S30 and S31 keys; 13, 2 and 4 marks on the data cards (19 in all); 14, 4 and 2 on the E38 display (20 in all); 3 and 3 on the E37 picture. No child's page prints a key. The section has no FIRM. I found three SOFTs and fixed two of them. The rest of the faults are in the days or the layers above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u02-5.md:62 | SOFT | other | Field 4 row E gives "fifteen and eleven" as the wrong-right example. errors.csv E gives "Unit contrast: 10 and 6; wrong 10, right 4", so the copy is stale. | Fixed: "Day 28: calls ten the gap between ten and six. Four are unmatched." |
| courses/math-grade-1/u02-5/opener.md:22 | SOFT | other | The opener says the rotating six are heard "in Synthesis". No part has that name in the new day shape; plan field 6 and the days hear them in Partners. | Fixed: "in Synthesis" became "in Partners". |
| docs/courses/math-grade-1/u02-5.md:87,102 | SOFT | other | The day 37 and 38 blocks list the ten-frame as the On your own tool for 21 and 20 minutes. Neither day's On your own names the frame; it is only in the materials. | Not changed. Add "(or the ten-frame)" after "pieces" in each day's On your own, or drop the tool line. |

Counts: 0 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv rows 37 and 38, column `note`: delete the two repeated copies of "Oa and Ob are one conference for half A; students mark dated S30. Half B receives the same prompts on day 38." (row 37) and of "Half B makes O paper marks on the dated S30 page while explaining; half A revises. E38 uses twenty invented choices." (row 38). Each sentence pair now appears three times; keep one copy.
For the layer above:
- s02.md U10 sets At home at 35 minutes on teaching days (39 at home: revisions 10, checking 5, puzzles 15, closure 5). This contradicts DEFAULTS.md "At home. 15 to 30 minutes" and section field 10, which uses 30. Change it to "At home, use 15 to 30 minutes (DEFAULTS.md)" and day 39 to "revisions 10, checking 5, paper puzzles 10 and closure 5".
- s02.md U3 row 37 gives two exit cards (3 + 3 = __ and 4 + __ = 8, answers "Six and four"). items.csv and days.csv hold only s02-X37 (3 + 3). Change U3 row 37 to the single 3 + 3 picture card, key 6, wrong 5 (H).
- s02.md U6 rows 37 and 38 keep the old-shape middle allocations ("practice taught small-number games for 25"; "connect ... for 10; ... practice and explain for 15"). Re-time them to the day shape used in days.csv (Warm-up 8/10, Teach 6/9, Together 12/8, On your own 21/20, Partners 8, Exit 5).
For the layers below: day 37, 38 and 39 At home blocks left out the plan field 10 home O minute, revision and numerical check (FIRM, fixed in the days; see days-2.5.md).
Checked / not checked:
- Checked: header counts; field 1 codes and verbs; field 3 O, Q, N and S keys and shapes against items.csv and s02.md field 5; E37 and E38 against items and wrongs; field 4 against errors.csv; field 6 minutes against days.csv and the day shape; marks counted in every SVG in data-cards, exit-37 and exit-38; key-exits copied word for word from items; safety (piece size, trays, no food or staples).
- Checked: rule 4. E37 (3 + 3) and E38 (14, 4, 10) numbers are absent from all teaching items and warm-ups. Ret38 shares only the answer 10 (12 lines and 2 dots), with a different case and picture.
- Not checked: later units' gate lines; the base text (not reachable); the blind key solves.
The read found 0 FIRM. Fixed and re-checked: none (the two SOFT fixes above are done).
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:2.5": {"courses/math-grade-1/u02-5/data-cards.md": "aa2f8b51f24a6473", "courses/math-grade-1/u02-5/exit-37.md": "d046660abaa0a947", "courses/math-grade-1/u02-5/exit-38.md": "81f714fa167ca91c", "courses/math-grade-1/u02-5/key-exits.md": "54ce444f25bb503d", "courses/math-grade-1/u02-5/opener.md": "afa53baaf3e0061e", "courses/math-grade-1/u02-5/story-explanation-notes.md": "b0c1ad2d98d505a8", "docs/courses/math-grade-1/u02-5.md": "52484a1c3b5a52d0"}} -->
