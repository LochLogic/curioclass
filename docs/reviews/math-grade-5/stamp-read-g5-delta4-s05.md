STATUS: FAIL
Node read: unit:math-grade-5:5 (docs/courses/math-grade-5/s05.md). Its diff changes day rows 62 to 67, 69 and 70. The parent diff only adds look-back rows for days 60 to 65 in days.csv.

## FIRM

Day rows 66, 67, 69 and 70 now ask for equations, numbers and a check, but the rules above them in field 5, which "hold on every day of the unit", were not changed to match. Each clash gives a likely answer two marks.

1. Line 84, Reasons, against changed rows 67 and 70. "Both share the same 2,368 into groups of 32" is a true reason, so 2 by line 84. Row 67 asks for two numbers, and u05-3 gives 0. The same holds for "0, because 10 more groups do not fit" on day 70.
   - Old: "Any true reason that answers the question counts, by any method."
   - New: "Any true reason that answers the question counts, by any method. Where the sheet asks for numbers, a reason without them is 0, even when it is true."
2. Line 78, After a wrong step, against rows 66 to 69. 22 x 20 = 44 has the right numbers in the right places and the student's own wrong answer, so 2 by line 78. u05-3 gives 0 A. Only day 58 is an exception.
   - Old: "On day 58 the product is part of each equation, so every equation must be true."
   - New: "On days 58 and 66 to 69 the product is part of each equation or step, so every one must be true."
3. Line 81, Equations turned around, against row 70 ("check by multiplication"). 4,305 divided by 41 = 105 as the check is "the matching true division", so 2 by line 81. u05-3 gives 0.
   - Old: "So does the matching true division."
   - New: "So does the matching true division, except where the sheet asks for a check by multiplying."

## SOFT

- Line 82. "An estimate given as the exact answer is 0 for the exact answer (D)." u05-3 gives D only when no step is shown. Add "when no step is shown" after D.
- Field 2, Practices. MP8 on day 70 is in u05-3 only, and frame.md line 42 gives MP8 to units 3 and 7. Add it here or drop it there.
- Goal map, day 67: "in pairs". The matching page is work alone.

## What was checked

Every number in the changed rows was computed again, and all are right: 27,002; 51,642; 9,702 and 14,980; 15,028; 123; 74 twice, with 10 more and 10 fewer; 114; 105, with 205 and 410. Rows 62 to 65 agree with the slips and rows in u05-2, and rows 66, 67, 69 and 70 with those in u05-3. No changed row tests less than its days.csv goal. Row 67 still compares two decompositions, and row 70 still has the zero, the quotient and the check. No row prints an answer that a child sees. No minutes changed. No older wording of the changed rows was found in u05-2 or u05-3.

## For the lower layers

- u05-3.md: its rulings are right and stay. The advised slip words for X67 (b) are in read-g5-u05-3.md.

RIPPLE: yes (after the three rule edits, look at u05-2 X63-3 and X65-3, which already agree with the new Reasons line, and at sections 5.4 and 5.5 when they are written)

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-5:5": {"docs/courses/math-grade-5/s05.md": "d37da837b2b9c969"}} -->
