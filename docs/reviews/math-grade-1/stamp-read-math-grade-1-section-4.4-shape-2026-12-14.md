STATUS: PASS
Line: section math-grade-1 4.4

Read cold: the section plan docs/courses/math-grade-1/u04-4.md in full and its eleven pieces (opener, numeral-retrieval, compare-cards, order-row, collection-check, exit-82 to exit-86, key-exits), against s04.md, the days.csv rows 82 to 86, and the items, wrongs, materials and handbacks rows of the section. Every pictured count was checked by script (cards 19 to 89, the E84 strip 46, 81, 81, 69, the E85 cards 27, 65, 62, the E86 scatters 33 and 37: all right). The exit stems, keys and wrongs on the pages match items.csv and wrongs.csv word for word. Found two FIRM, both fixed: the plan's day 83 Warm-up allowed two repairs, and the retrieval sheet's rows did not match the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u04-4.md:83 | FIRM | timing | Day 83 Warm-up held two repairs: the single-digit repair ("the full five minutes") and "C repair if many, 5 min", plus the return and the fact. That is 5 + 5 + 1 > 10 min. It also breaks DEFAULTS.md and LESSON-DAY.md: a warm-up holds one repair of at most 5 minutes. | Added: "C repair if many, 5 min, only when the single-digit repair did not run (one repair a warm-up); else the C children go to the small group." (The small group already pulls the C children.) |
| courses/math-grade-1/u04-4/numeral-retrieval.md:11-17 | FIRM | content | The plan (day 82 Warm-up) asks for "a picture of two matched rows", and the keys and the small group say "matched square to square" and "match row to row". The sheet printed the two rows side by side in separate cells, so nothing lines up square to square. | Each pair (6 and 9, 4 and 7, 5 and 8) is now one block: one row above the other, same spacing, so the squares line up. The numbers and counts are unchanged. |
| courses/math-grade-1/u04-4/exit-82.md:13 | SOFT | other | The line "Comparison ______" is on a words-only, no-signs day. "Comparison" is a day 83 word, and the blank invites a sign. | Change the label to "Greater ______" (item s04-X82: the printed task; left for the owner). |
| courses/math-grade-1/u04-4/compare-cards.md:7 | SOFT | one-adult | Before class on day 82 the teacher cuts 30 sets of ten cards (300 cards) and bands each set with a flap. It fits before class, not in class time, but it is a heavy load. | Note a paper cutter, or let children cut their own sheet on day 81 or at another time. |
| courses/math-grade-1/u04-1/key-practice.md:40-52 (section 4.1's file) | SOFT | other | The section 4.4 practice key lines are stale. They miss 50 > 44 (day 83); 23 < 25 < 32 and 44 < 50 < 71 (day 85); the 12 label fixed to 21 and the bag of 13 (day 86); ten less than 19 (day 82 small group). | For the 4.1 owner: add those lines. Not edited (not this section's file). |

Counts: 2 FIRM, 3 SOFT.
Items whose printed task or key changed: s04-R82a, s04-P82r-2, s04-P82-1 (picture layout only: rows stacked; stems, numbers and keys unchanged).
Data fixes for the lead:
- materials.csv "Comparison cards": per pair -> student. Day 82 gives each child their own five pairs, and day 83 gives each child three signs. Add to the note: "per pair on day 84 (marked cards)".
- materials.csv "Ones flap": per pair -> student (each child has one flap, days 82 and 83).
- materials.csv "Least to greatest" and "Count and check": per pair -> room. The pieces and days say per class, printed large.
- materials.csv "Counted paper-square bags" note: "sets of 22, 25, 19 and 21 (day 86)" -> "sets of 22, 25, 19 and 21 and a bag of 13 (day 86)".
For the layer above:
- s04.md U3 exit table rows 83, 84 and 85 disagree with items.csv. Row 83 says "Are 63 > 58 and 34 > 38 true?", but s04-X83a/b ask "what does the sign say" on 38 < 34. Row 84 has the chain 15, 21, 21, 18, but s04-X84/b/c use the strip 46, 81, 81, 69. Row 85 asks for a "chain and each deciding place", but s04-X85/b/c ask for an order, then two signs. Rewrite the three rows from items.csv. Evidence: the days.csv day 84 note already points to "section 4.4 field 3".
- s04.md U6, day 83 ("read true and false comparisons") and day 85 ("order classroom collection records"): those parts take the exits' own shapes (rule 4). Change them to "turn a sign to match a spoken comparison" and "insert one card into a row already in order", as u04-4.md field 6 already lists.
For the layers below: day faults are in days-4.4.md: d082 Warm-up timing, d083 two repairs, d084 tray count, d085 shared sticks, all fixed.
Checked / not checked:
- Checked: plan fields against s04.md and days.csv; every item copy against items/wrongs; every picture count; keys; safety lines; the family note; the practice-number list against exit and P numbers.
- Not checked: the base text (unreachable); section 4.5's pieces past day 87's E86 hand-off.
The read found 2 FIRM. Fixed and re-checked:
1. u04-4.md line 83: one repair a day 83 warm-up; C goes to the small group when the single-digit repair runs.
2. numeral-retrieval.md: the three pairs are printed as rows one above the other, so they match square to square.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:4.4": {"courses/math-grade-1/u04-4/collection-check.md": "3d327440c5d78491", "courses/math-grade-1/u04-4/compare-cards.md": "ea1c231f98ec1879", "courses/math-grade-1/u04-4/exit-82.md": "9e9a7b86c5a26f2f", "courses/math-grade-1/u04-4/exit-83.md": "940506d0605b02ef", "courses/math-grade-1/u04-4/exit-84.md": "5a5431ef257e1621", "courses/math-grade-1/u04-4/exit-85.md": "e64e5935784b3579", "courses/math-grade-1/u04-4/exit-86.md": "b5fc3edfee70e7f5", "courses/math-grade-1/u04-4/key-exits.md": "4c1e7b6f80361078", "courses/math-grade-1/u04-4/numeral-retrieval.md": "b6cc8ff654e65545", "courses/math-grade-1/u04-4/opener.md": "61dc6ad043b3472d", "courses/math-grade-1/u04-4/order-row.md": "08383c2d72c8134d", "docs/courses/math-grade-1/u04-4.md": "f7ea40f91d07c64c"}} -->
