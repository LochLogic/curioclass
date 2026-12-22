STATUS: PASS
Line: delta unit:math-grade-3:5
RIPPLE: none

Four lines of docs/courses/math-grade-3/s05.md changed, and the parent is unchanged. (1) Line 58, item 3 Equation Positions: three equations were renumbered. They are now □ ÷ 3 = 30, 88 ÷ □ = 4 and 76 ÷ 4 = □, with answers 90, 22 and 19, and the F wrong is now "ten". The old equations 72 ÷ 3 = 24, 96 ÷ 4 = 24 and 84 ÷ 4 = 21 collided with the Story Grid's 72 ÷ 3 and 96 ÷ 4 cells and with the Mira two-step case's 84 ÷ 4. (2) Line 64: the reservation now names all six equations and their fact families. (3) Line 74, Two-Step Record: the teacher now begins feedback on detached first panels during the second case. (4) Line 85: the item 3 look-for sample now matches the new numbers.

What I checked:
- All six keys solve correctly: 29, 23, 68, 90, 22, 19.
- Every total stays within 100, and the F wrong (30 ÷ 3 = 10) is right.
- Item 3 still matches section 5.3. docs/courses/math-grade-3/u05-3.md:40 already has the new key.
- It also matches data. items.csv s05-E3a to s05-E3f (rows 868 to 873) and wrongs.csv s05-E3d (10, F) agree. ledger.csv row 824 gives the same values and checks.
- No collisions with the new reserved fact families. I searched sections 5.1 to 5.3, every piece under courses/math-grade-3/u05-*/ and the unit 5 rows of items.csv for 87/3, 92/4, 2 × 34, 90 ÷ 3, 88 ÷ 22 or 88 ÷ 4, and 76 ÷ 4 or 4 × 19, in either order. None of them appear in teaching, practice or exits before day 88. 3 × 19 on day 81 and 3 × 23 on day 91 are different families.
- The day 89 change agrees with courses/math-grade-3/u05-3/opener.md: collect the first panel before the second, and mark thirty first panels at twenty seconds each during the second panel.
- Day 89 minutes still add up: 24 + 5 + 5 + 21 + 5 = 60.
- The changed lines have no em dashes and use US spelling.
- `scripts/unitplan.py check math-grade-3` reports PASS for s05.md and for every other unit and section plan.
- No day pages for days 88 to 89 exist yet, so I did not run daycheck.

Verdict: every changed line is correct and fits both the layer above and the layers below. No fixes were made.

| File:line | Severity | What | Fix |
|---|---|---|---|
| none | none | No faults found in the changed lines | none |

For the layer above: none

Data fixes for the lead: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-3:5": {"docs/courses/math-grade-3/s05.md": "a1c523a33da71a23"}} -->
