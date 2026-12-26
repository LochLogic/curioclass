STATUS: FAIL

Node: section:math-grade-4:6.3, delta.
Checked: opener, plan blocks for days 89 to 93, exit sheets, item rows s06-P3, P5, P6 and P7, and how lesson.py prints the look-fors on the record. The new P5 look-for agrees with the sheet and the rule. P6 and P7 agree.

Rule tried on real wrong answers (opener, record note, printed look-fors, sheet labels):
- P2, bare 12,000 with no unit on the scale: equation yes, unit no, circle the unit. The question "Which unit does the question ask for?" leads to milliliters.
- P2, 6 × 2 = 12 liters: equation yes, unit no, scale judged 0 to 12. Circle the unit. "Does your number fit that unit?" shows that 12 does not fit milliliters.
- P2, 12 milliliters: equation no, circle the equation.
- P3, $470: equation yes, unit no, circle the unit. 470 does not fit dollars, so the child can find it.
- P5, 300 ounces and 37 packets: equation no (48 ounces is part of it), circle the equation. "Is your working right?" sends the child back to 3 × 16.
- P7, 1 7/8 with no unit: equation yes, unit no although the scale prints "feet". Circle the unit.
- P1, P4, P5, P6 bare numbers: the unit is printed at the answer line, so yes.

FIRM 1. data/plans/math-grade-4/items.csv, row s06-P3, steps cell (printed on the Unit 6 Record as "End 3 look-fors").
The opener and the record say a unit printed with the answer counts. This look-for still asks for the unit to be written. A child who writes 4.70 on the printed line "Total in dollars:" is a yes by the opener and a no by the look-for. The second teacher circles the unit, and the board question gives the child nothing to find. P1 and P5 were changed for this in 7067245b07; P3 was missed.
Old: `Unit: $4.70 for the total, with cents or dollars written where they belong.`
New: `Unit: dollars that match the student’s own cents, such as $4.70 for 470 cents. The printed word “dollars” counts.`
Checked against: u06-3/opener.md Marking (written or printed; dollars match own cents), u06-1/record.md note (printed unit counts), s06.md Scoring (dollars must match own cents, $470 is a no), the key ($470 and 4.70 cents stay wrong; 4.70 cents is an answer in another unit). All agree.

RIPPLE: yes (the Unit 6 Record prints the P3 look-for; after the fix, look at section 6.3 and at P3 on day 89. No other text needs to change.)

<!-- read-kind delta -->
<!-- read-hashes {"section:math-grade-4:6.3": {"courses/math-grade-4/u06-3/around-the-edge.md": "cf64ce0a674f9718", "courses/math-grade-4/u06-3/exit-89.md": "94bde933ac308b33", "courses/math-grade-4/u06-3/exit-90.md": "5c970db100b364ad", "courses/math-grade-4/u06-3/exit-91.md": "03f86375428ef374", "courses/math-grade-4/u06-3/exit-92.md": "51215c9a2fb36def", "courses/math-grade-4/u06-3/exit-93.md": "1bf4b7fe21298f66", "courses/math-grade-4/u06-3/fraction-lengths-and-yards.md": "7599c0a8d1d45a5d", "courses/math-grade-4/u06-3/key-practice.md": "11c4da39f6ad8cc1", "courses/math-grade-4/u06-3/opener.md": "b000be302122319a", "courses/math-grade-4/u06-3/rectangles-in-smaller-units.md": "394e85a78674c2b9", "courses/math-grade-4/u06-3/time-and-price-stories.md": "0a11fefadc734218", "courses/math-grade-4/u06-3/weight-and-volume-problems.md": "cf094e2a0f685197", "docs/courses/math-grade-4/u06-3.md": "7c8a378205db196c"}} -->
