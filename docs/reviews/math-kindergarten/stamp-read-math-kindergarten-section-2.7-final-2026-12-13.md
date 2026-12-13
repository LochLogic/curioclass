STATUS: PASS
Line: section math-kindergarten 2.7

I read the section plan docs/courses/math-kindergarten/u02-7.md in full and every piece in courses/math-kindergarten/u02-7/ (opener, teacher-key, practice-records, practice-41/42/43, check-p41a/b, check-p42a/b/c, check-p43, heard-41/42/43, exit-41/42/43, color-squares, border-repair, category-record, shape-cards, length-pattern-cards, mitten-sock-pieces, food-pieces, one-more-record). I judged them against s02.md, the days.csv rows for days 41 to 44, the items, wrongs, errors, materials and handbacks rows they use, DEFAULTS.md, UNIT-PLAN.md and LESSON-DAY.md. I found no FIRM fault in the plan or pieces. The plan's days, kinds, goals, codes, exits, owned F4 items, timings and repair arithmetic agree with the unit plan and data. I counted every picture by its SVG objects and they match the plan and keys:
- Color squares: 3 red, 5 blue, 8 green on the fronts. The backs have 2+1, 2+3 and 4+4 single and double borders, which makes 8 and 8.
- Day 42 started border record: 9 and 7, which becomes 8 and 8.
- E41: 4 mittens and 7 socks, plus the icons.
- E42: 2 short and 3 long striped, 4 short and 1 long plain, which makes 6 short and 4 long.
- F4 cards: 2 circles, 4 squares, 6 triangles.
- P42c: the long mat (8) comes first and the short mat (3) second.
- P43: 10 peppers. O43: 8 loops and a 5 card. Border repair: 2 singles on the left, 5 doubles and 1 single on the right.
- F1: 5 and 4 occupied cells, the empty cell at bottom right, and 1 tab outside.

No child page prints a key. I left four SOFT faults; two of them got small fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u02-7/heard-41.md:16 | SOFT | content | O41's "striped card" has no stripes of its own. It is an unfilled frame, and the striped mat shows through it. The plan asks for separate exemplars and a striped card, so a child may answer "it is on the stripes". | Left unchanged: a picture is changed only for a FIRM fault. On a later redraw, give the card a white fill and its own stripes. |
| courses/math-kindergarten/u02-7/shape-cards.md:14 | SOFT | content | Each F4 shape is printed inside a square card outline, so every card is itself a square. The mats show bare icons. | Left unchanged (F4 picture). Suggest cutting along the shape or dropping the card outline on a later redraw. |
| courses/math-kindergarten/u02-7/food-pieces.md:8 (also mitten-sock-pieces.md, color-squares.md) | SOFT | safety | At full page width the printed pieces are about 0.3 in (mushrooms), 0.4 in (mittens and socks) and 0.75 in (squares). The section's own rule is "large adult-cut pieces; replace anything small enough to swallow". | Fixed in food-pieces.md teacher_note: "Enlarge or hand-draw so each mushroom card is at least 1.25 inches (3 cm) across, and cut cards, not outlines." Mitten-sock-pieces are only optional overlays. Color squares: print them enlarged on a later pass. |
| docs/courses/math-kindergarten/u02-7.md:246 | SOFT | other | Field 7 dropped the unit plan's day 42 planned question, "Why did the counts change when the sorting rule changed?" (s02.md line 269). | Fixed: Day 42 now asks that question and "Why can the groups trade places?". d042 warm-up line 28 now asks it, with the expected answer the page already gave. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: Day 44 had four FIRM faults, all fixed in d044.md (see days-2.7.md):
- It returned s02-P43 on day 44 against plan field 6 and handbacks.csv 43 to 45.
- Its paper block allowed 10 working minutes, but the plan allows 12 for M3 and 13 for F2/F3.
- Its At home block was 40 minutes against DEFAULTS 15 to 30 and plan field 10.
- It named no work for the other children during conferences.
Checked / not checked:
- Checked: every plan field against s02.md and days.csv; the timing arithmetic in fields 3 and 6; every piece's pictures, by SVG object counts; the teacher key against items.csv; materials and handbacks rows; error letters against errors.csv; standards verbs; spelling and em dashes.
- Not checked: the Illustrative Mathematics lesson 22 source text; the other sections' pieces beyond whether they exist; the built HTML keys (d04N-key.html).
The read found 0 FIRM. Fixed and re-checked: none (plus the two SOFT fixes above: the plan line 246 question and the food-pieces.md teacher_note; I also lower-cased "Five" mid-sentence at plan line 13).
daycheck.py after fixes: clean (one NOTE on d044 that names no respond group, which the plan intends: day 44 has no repair)

<!-- read-hashes {"section:math-kindergarten:2.7": {"courses/math-kindergarten/u02-7/border-repair.md": "3b4d49f7173fdaea", "courses/math-kindergarten/u02-7/category-record.md": "bb7ee18567062eee", "courses/math-kindergarten/u02-7/check-p41a.md": "045d2c2e57ad65e7", "courses/math-kindergarten/u02-7/check-p41b.md": "9631cd45dfaee8b6", "courses/math-kindergarten/u02-7/check-p42a.md": "5ac9f57e88d88382", "courses/math-kindergarten/u02-7/check-p42b.md": "80bab66ed3bde0a6", "courses/math-kindergarten/u02-7/check-p42c.md": "e4593386c5bd34e0", "courses/math-kindergarten/u02-7/check-p43.md": "a7a4ade73328a8f1", "courses/math-kindergarten/u02-7/color-squares.md": "06aa36b194b1e4fa", "courses/math-kindergarten/u02-7/exit-41.md": "c98448dc2d3d72c4", "courses/math-kindergarten/u02-7/exit-42.md": "35472d28b70ccf4a", "courses/math-kindergarten/u02-7/exit-43.md": "42f7f5083ae7ef88", "courses/math-kindergarten/u02-7/food-pieces.md": "6a6cc1e1b2dd911a", "courses/math-kindergarten/u02-7/heard-41.md": "78f7eb50e5045dce", "courses/math-kindergarten/u02-7/heard-42.md": "1c9d1bf89206e310", "courses/math-kindergarten/u02-7/heard-43.md": "21eb520377bf68bf", "courses/math-kindergarten/u02-7/length-pattern-cards.md": "731967637ab4756a", "courses/math-kindergarten/u02-7/mitten-sock-pieces.md": "94a3e6feb4627c38", "courses/math-kindergarten/u02-7/one-more-record.md": "b113311cfa208a00", "courses/math-kindergarten/u02-7/opener.md": "68d9b75707611551", "courses/math-kindergarten/u02-7/practice-41.md": "3d46613fb51a6fb8", "courses/math-kindergarten/u02-7/practice-42.md": "76dacf50c295210d", "courses/math-kindergarten/u02-7/practice-43.md": "92321faea0b8a78d", "courses/math-kindergarten/u02-7/practice-records.md": "1bca9eef5e5c16fe", "courses/math-kindergarten/u02-7/shape-cards.md": "e088209c0aca5e37", "courses/math-kindergarten/u02-7/teacher-key.md": "a2589be2577370c5", "docs/courses/math-kindergarten/u02-7.md": "0a1469b7edf969a7"}} -->
