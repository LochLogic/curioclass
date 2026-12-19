STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:5
RIPPLE: none

Two lines changed in s05.md. The readiness-repair paragraph now names the second meeting on each path: day 60 on the full and 86-session years, in the first ten minutes of On your own; day 62 on the seven-meeting path, at the opening while peers read receipts. Item 8 (ALL2.K2) is reworded from a question to "explain how...". The parent diff is empty. The current file matches the JSON's "+" side. The days named are right for each path, and the item is unchanged in what it asks.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s05.md:41 | SOFT | "In seven meetings" names the two-session path less plainly than line 5's "two-session path". | Optional: "On the two-session path (seven meetings)". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- The 86-session year folds 61 into 59 and 64 into 63 (scope "A year about 10 days short"), so 60 stays and is the second meeting. The two-session path keeps 59, 62, ... (s05 line 5; scope "Unit 5 (10 to 7)"), so 62 is the second meeting. This agrees with line 5 and with field 5's 62 budget ("10 for the readiness repair or independent receipt reading").
- Day 60 has a 10-minute "On your own: readiness repair" in u05-1 (checked only to confirm), so "first ten minutes of On your own" fits. Five plus five covers both gaps.
- Item 8 still matches days.csv day 67 (ALL2.K2 answered privately, scored only for a reason). The look-fors are unchanged.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:5": {"docs/courses/career-exploration-grades-6-to-8/s05.md": "f34f6f3048e5b5dd"}} -->
<!-- read-kind delta -->
