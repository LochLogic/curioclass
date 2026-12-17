STATUS: PASS
Line: section math-grade-1 3.2

Read cold: the section plan docs/courses/math-grade-1/u03-2.md in full and its 15 pieces (opener, cover-flap, flag-retrieval, story-cards-45, exit-45 to exit-49, key-exits, teen-retrieval, ten-build-record, teen-equation-cards, double-ten-frame, foldable-ten-strip), against s03.md, the days.csv rows 45 to 49, and the items, wrongs, handbacks and materials rows of the section. The pieces are sound: every picture counts right (16 hearts, 12 dots, 7 on a frame, a 10-cell stick, 10 and 7 dots), no child page prints a key, stories are invented and one actor, safety holds. The plan as found was not: ten FIRMs, all stale copies of item or handback data left over from the 2026-12-14 re-time, so the plan contradicted its own day blocks, the days and the data. All ten were fixed in the plan; nothing else changed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-2.md:19 | FIRM | handoff | E44 said to return in "day 45 small group (On your own)"; handbacks.csv 44->45 and the plan's own day 45 block put it in the warm-up | "E44 (day 45 warm-up)" |
| u03-2.md:19 | FIRM | handoff | R47 said to return in "day 48's small group"; handbacks.csv (own, 10 min) and the day 48 block have every child rebuild in On your own | "returns in day 48's On your own" |
| u03-2.md:44-47 | FIRM | other | Field 4 "If many made it" put the repair for A, B, F and K in the next day's small group; handbacks.csv and the plan's day blocks put the many-case in the warm-up (the small group takes the few) | each row now names the warm-up, 5 minutes; B and F name the class letter, otherwise the day 49 small group |
| u03-2.md:66 | FIRM | content | Day 45 On your own stories copied as □ + 5 = 7, □ + 2 = 6 (keys 2, 4); items s03-P45-3/4 and the day are □ + 3 = 9, □ + 2 = 6 (keys 6, 4). The old key 2 was also E45's answer | "□ + 3 = 9, □ + 2 = 6 (keys 6, 4)" |
| u03-2.md:79 | FIRM | content | Day 46 Together copied as 3 + 9, 10 − 4, 5 + 5 (12, 6, 10); items s03-P46t-1..3 and the day are 1 + 5, 5 − 3, 5 + 5 (6, 2, 10) | replaced with the item cards and keys |
| u03-2.md:94 | FIRM | content | Day 47 bags "13 or 17"; items s03-P47-12/14 (the On your own items; 13 and 17 are spare), the day, the opener and the student page use 12 or 14 | "a bag of 12 or 14 pieces" (days.csv note: data fix below) |
| u03-2.md:107 | FIRM | content | Day 48 Together "19, then 15"; items s03-P48t-15/12 and the day are 15, then 12 | "15, then 12 ... Keys: 10 + 5, 10 + 2" |
| u03-2.md:108 | FIRM | content | Day 48 builds "14, 17, 12"; items s03-P48-14/18/12 and the day are 14, 18, 12 (daycheck NOTE) | "cards 14, 18, 12" |
| u03-2.md:121 | FIRM | content | Day 49 Together "10 + □ = 16, □ + 8 = 18" (6, 10); items s03-P49-1/2 and the card piece are 10 + □ = 12, □ + 8 = 18 (2, 10) | replaced with the item cards and keys |
| u03-2.md:122 | FIRM | content, rule4 | Day 49 On your own "10 + □ = 13, □ + 6 = 16" (3, 10); items s03-P49-4/5 and the card piece are 10 + □ = 18, □ + 2 = 12 (8, 10). The old 10 + □ = 13 also reused E48's 13 and 3 | "10 + 5 = □, 10 + □ = 18, □ + 2 = 12 (keys 15, 8, 10)" |
| exit-46.md | SOFT | other | Third routine picture is labeled "sort"; the plan, key and day call it "pattern sort" | label "pattern sort" when next edited |
| u03-2.md:14 | SOFT | other | MP.6 is placed on day 49 with "10 + 6 = 16"; the day only asks about the 1 in 16 in Partners | name the day 49 Partners question as the MP.6 task |

Counts: 10 FIRM, 2 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead:
- days.csv day 47 `note`: "Bags hold 13, 15, 17 or 18, never 11 or 16." -> "Bags hold 12, 14, 15 or 18, never 11, 13, 16 or 17." (items s03-P47-12/14 are the On your own items, s03-P47-13/17 are path spare; day 47, opener and plan use 12 and 14.)
- materials.csv "Teen equation cards": per `pair` -> `room` (day 49 cuts one set for the class display; the cards are also printed on the student page).
For the layer above:
- s03.md U3 rows 45 to 49 do not match items.csv: E45 (boats, three arrive, 9) vs the cups story; E46 (2 + 2, 10 - 5) vs 5 + 3; E48 (three ones in view, 10 + __ = 13) vs ones hidden under a card; E49 adds 17 - 10 = __. Change the U3 rows to the items.csv stems, or mark U3 as superseded by items.csv.
- s03.md U6 rows 45 to 49 still give the pre-2026-12-14 shape (model 10, practice 25, discuss 10); days.csv check_min gives Warm-up, Teach, Together, On your own, Partners, Exit. Re-time U6.
- s03.md U10's 35-minute home path is past DEFAULTS.md's 15 to 30 (already flagged in plan field 10).
For the layers below: none (no day fault; the days already matched the data the plan had drifted from).
Checked / not checked:
- Checked: every field of the plan against s03, days.csv, items, wrongs, handbacks, materials; every piece's counts, labels and keys; rule 4 across the section; safety; dayshape.py (no line for the plan).
- Not checked: other sections' pieces beyond leans_on use; the blind solve of every item (key read follows).
The read found 10 FIRM. Fixed and re-checked:
1. u03-2.md field 2: E44 returns in the day 45 warm-up.
2. u03-2.md field 2: R47 returns in day 48's On your own.
3. u03-2.md field 4: A, B, F, K many-case repairs moved to the warm-up.
4. u03-2.md day 45 On your own stories and keys.
5. u03-2.md day 46 Together cards and keys.
6. u03-2.md day 47 bag sizes 12 or 14.
7. u03-2.md day 48 Together teens and keys.
8. u03-2.md day 48 build cards 14, 18, 12.
9. u03-2.md day 49 Together cards and keys.
10. u03-2.md day 49 On your own cards and keys.
daycheck.py after fixes: clean (the day 48 NOTE about 17 is gone).

<!-- read-hashes {"section:math-grade-1:3.2": {"courses/math-grade-1/u03-2/cover-flap.md": "61342c1d8c6e35b3", "courses/math-grade-1/u03-2/double-ten-frame.md": "eac8ee71a63553c4", "courses/math-grade-1/u03-2/exit-45.md": "cd0aca14a45e2969", "courses/math-grade-1/u03-2/exit-46.md": "809e8da6e3aadf04", "courses/math-grade-1/u03-2/exit-47.md": "16aa532feb3e2165", "courses/math-grade-1/u03-2/exit-48.md": "58812a334b31285f", "courses/math-grade-1/u03-2/exit-49.md": "57fa4d3765790504", "courses/math-grade-1/u03-2/flag-retrieval.md": "09aaf6ba7decb693", "courses/math-grade-1/u03-2/foldable-ten-strip.md": "9f00382035ce2052", "courses/math-grade-1/u03-2/key-exits.md": "4869c7da3ce3a6a0", "courses/math-grade-1/u03-2/opener.md": "0e7690f842da8437", "courses/math-grade-1/u03-2/story-cards-45.md": "b74e3a8fc6e880df", "courses/math-grade-1/u03-2/teen-equation-cards.md": "54c40ec5122d1716", "courses/math-grade-1/u03-2/teen-retrieval.md": "1ce5d8bae2ee4f9d", "courses/math-grade-1/u03-2/ten-build-record.md": "59d30f5ee835f3ae", "docs/courses/math-grade-1/u03-2.md": "6400185514d44a13"}} -->
