STATUS: PASS
Line: unit math-grade-1 05 (trusted final read)

Read docs/courses/math-grade-1/s05.md in full against the frame's unit 5 row (food drive note, models), the scope and sequence's unit 5 section and focus table, days.csv rows 96 to 112, the progression rows m1-add-no-new-ten and m1-add-within-100, and the CCSS text for 1.NBT.C.4. The span, sections, kinds, codes and day list match data. Every sum, intermediate equality, error example and wrong-answer value is correct. The record covers all of 1.NBT.C.4: tens added to tens, two-digit plus one-digit and two-digit plus two-digit, each with and without a new ten. Focus is 810 of 810, and the book context replaces the food drive as the frame asks. Two FIRMs were found. First, the plan gave day 108's Addition record 18 minutes, but the days.csv note and check_min give 20. Second, the plan named connecting cubes as the base kit, but days.csv supplies and safety list only adult-precut paper ten-sticks and singles. Verdict as found: FAIL. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s05.md:60,197,215 | FIRM | contradicts days.csv | The Addition record on day 108 is given "eighteen working minutes" (field 5, U6, U10). The days.csv day 108 note says "All children make P1 through P5 in twenty minutes", and check_min says "Addition record 20". | Twenty minutes, two for directions and eighteen on the items. In U6, practice becomes ten so the middle still totals 45. U10 says twenty-minute. |
| docs/courses/math-grade-1/s05.md:113 | FIRM | supplies and safety vs days.csv | Field 8 makes connecting cubes the base kit and says "precutting applies to the stand-in only". days.csv supplies for days 96 to 109 list only "marked ten-sticks and large singles (adult-precut paper strips and squares or drawn strips and dots)", with trays, out of mouths and adult count-back. | Rewrite the supplies to the days.csv kit and its safety line, and say that "towers" in the plan means these ten-sticks. |
| docs/courses/math-grade-1/s05.md:106 | SOFT | clarity | "Paper comparison against the displayed answer key" does not say which work the children compare. | Name it: the familiar-practice sums. |
| docs/courses/math-grade-1/s05.md:17 | SOFT | data tag | MP.7 is placed on day 97 in the plan, but days.csv names an MP only on day 106. | Add "MP.7" to the day 97 note at the next data pass, or leave it as is. |
| docs/courses/math-grade-1/s05.md:32-34 | SOFT | generated text | The "Earlier rows this unit assumes" lead-in has nothing under it. | Generator: print "none beyond the retrieval rows below". |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none
For the layers below:
- U6 minute splits (for example, day 96 practice 25 and exit 5) differ from days.csv check_min (practice 22, exit 8, plus "Return and repair 10" on most days). The day pages should follow check_min.

Checked:
- Span 96 to 110, sections 5.1 to 5.4, kinds 8/3/3/1, and the day list against days.csv by script
- Retrieval on day 96; response on days 111 and 112
- Every exit, P1 to P5 and F key, the error-register sums, the day 108 to 110 minutes (P5 rotation: 15 children in 15 minutes, twice) and focus 810
- Limits (sums through 100, no algorithm or general subtraction) against the progression rows and CCSS
- MP.7 and MP.3 tasks; the double ten-frame on day 100 against the frame's models table
- Book-collection sensitivity, supplies and safety
- Sources; unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 5 (line 60), U6 day 108 (line 197) and U10 (line 215): the Addition record is now twenty minutes (two for directions, eighteen on the items), and day 108's practice is ten.
2. s05.md field 8 (line 113): the supplies are now the days.csv kit of adult-precut paper ten-sticks and squares, or drawn strips and dots, with trays, out of mouths and adult count-back; "towers" is defined as these ten-sticks.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:5": {"docs/courses/math-grade-1/s05.md": "491d43bffa6f4fac"}} -->
