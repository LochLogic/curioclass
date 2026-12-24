STATUS: PASS

Node read: section:math-grade-5:6.3 (small-change read: its own diff and the diff of its parent)

## Checked

- Board key: all 14 rows (part, tick, circle and letter) and the rules at the top match the plan table, compared by script. Each form is right: .6 is 0.6; "10 times more" counts for the 6 on the right, and "10 times smaller" is circled for the 6 on the left, as in the scoring table.
- Every sentence of the two scoring tables was searched for in the answer key, exit key and items.csv (days 87 and 88 pages too). The only differences are cross-references that each copy spells out in its own words.
- Same-digits rule: the two times have the same whole number and the same number of decimal places. Different digits in the same places prove that they are not equal, so it is true for 164.958 and 164.962, and for 18.267 and 18.274. It appears only for those two marks. A false statement still earns 0. wrongs.csv does not state the rule, and none of its rows disagrees with it.
- The added rarer answers (8 thousandths and 5 thousandths; in the tenths place; 2/100; 7/1000) agree in plan, key and wrongs.csv.
- Rounding and halfway numbers were computed again. The days add to 60. The 45-minute plans for days 88, 89 and 90 add to 45.
- lesson_course.py: 0 failures for days 87 to 90. unitplan.py: PASS for this plan.

## Findings

FIRM: none.

- SOFT, docs/courses/math-grade-5/u06-3.md rows R1-7 and X90-4c, and their copies (key-unit-check.md 1(c), key-exits.md question 4(b), items.csv): the rule is right, but its examples stop at two digits. A single-digit answer such as "No, one has 8 and the other has 2" counts by the rule, while the next column gives 0 to "the thousandths are different". Fix: "Comparing the digits in the same places of both times counts, such as 958 and 962, 58 and 62, or 8 and 2." 
- SOFT, key-exits.md, the general rule "Reasons": it leaves out "To show that two numbers are not equal, writing both numbers is enough", which the unit plan and answer key have. The question 4(b) entry says it, so no mark changes.
- SOFT, X90-2a: it names 0.2 and 0.009 alone as 0, but not 2/10 and 9/1000, as T2-2 now does. The general rule on expanded form decides it.

## For the lower layers

None.

RIPPLE: none

<!-- read-kind delta -->
<!-- read-hashes {"section:math-grade-5:6.3": {"courses/math-grade-5/u06-3/board-day-88.md": "21e0bc1b86a62fcd", "courses/math-grade-5/u06-3/board-day-90.md": "09bd20965bffb9b2", "courses/math-grade-5/u06-3/exit-87.md": "c6800243d60f7448", "courses/math-grade-5/u06-3/exit-88.md": "a6377ac77100d503", "courses/math-grade-5/u06-3/exit-90.md": "6cb89a4b20ab0910", "courses/math-grade-5/u06-3/in-order.md": "8c8b87e34dd69fa9", "courses/math-grade-5/u06-3/key-board-day-90.md": "42702ce53546ea04", "courses/math-grade-5/u06-3/key-exits.md": "3ce5bb382bda28ee", "courses/math-grade-5/u06-3/key-practice.md": "d0c5ea11f8d327f4", "courses/math-grade-5/u06-3/key-unit-check.md": "8d4fed30725bae0f", "courses/math-grade-5/u06-3/opener.md": "0b0a9969bfa1341b", "courses/math-grade-5/u06-3/repair-boxes.md": "f2c34181f7333e1e", "courses/math-grade-5/u06-3/unit-check-one-large.md": "7801ca8111f069c8", "courses/math-grade-5/u06-3/unit-check-one.md": "e7a6d8d4a4908722", "courses/math-grade-5/u06-3/unit-check-two-large.md": "d9f1999d03f3e95b", "courses/math-grade-5/u06-3/unit-check-two.md": "a553f4d474283346", "docs/courses/math-grade-5/u06-3.md": "4c13265eb5bc557f"}} -->
