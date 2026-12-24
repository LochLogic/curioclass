STATUS: FAIL

Nodes read: unit:math-grade-5:5 (its diff and its parent's diff). The script shows five changed lines since the last filed read, not one. All were judged.

FIRM
1. `docs/courses/math-grade-5/s05.md`, field 5, "After a wrong step", new last sentence. It gives a common day 58 answer two marks. A student labels the sides right and writes 60 x 40 = 240 in a part. These rules "hold on every day". The equations are a mark apart from the total, the right numbers are in the right places, and 240 is the student's own wrong answer, so this rule gives 2. Row X58-2, the day 58 page and items.csv say "a true equation in every one of the six parts" and "a wrong fact costs only this mark", so they give 0. Losing a zero in one part is a slip that several students will make. The row fits the day's goal, so keep the row and limit the rule.
   - Old: "even when it holds the student's own wrong answer."
   - New: "even when it holds the student's own wrong answer. On day 58 the product is part of each equation, so every equation must be true."
   - No change is needed in `u05-1.md`, `d058.md` or items.csv.

SOFT
- "Reasons": "Comparing two numbers is a reason" sits beside day 59's ruling that 8,128 shown twice is 0. The same bullet already says a found answer is not a reason, so the result is one way.

Checked: "Blank" now fits X58-2 (one empty part is C, all six empty is a blank). The day 58 exit line matches the slip, the section plan and items.csv; 8,000 + 2,400 + 120 + 400 + 120 + 6 = 11,046. The parent's change only adds what days 57 to 59 retrieve, and the section's warm-ups do that. The new equation sentence is right for S1, T1 and day 71. `unitplan.py check` passes.

For the lower layers: none.

RIPPLE: none (the lower pages already say what the fixed rule will say)

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-5:5": {"docs/courses/math-grade-5/s05.md": "d2d808e6f0f868f3"}} -->
