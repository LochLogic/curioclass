STATUS: PASS
Line: delta unit:science-grade-6:1
RIPPLE: none

Unit 1 (days 1 to 25 or so) leans on no row in the parent diff: the diff changes only days 92 to 134 (retrieves values on days 92, 94, 97, 98, 101, 105, 106, 109, 113, 116 and 128; assess = observe on days 112, 113, 114, 133 and 134). I grepped s01.md for every day 92 to 134 pointer and found none; its day list, readiness check on day 1 and assessment rows sit outside the changed lines. Verdict: nothing in the parent diff breaks this unit plan. scripts/unitplan.py check science-grade-6 passes s01.md and its section plans.

No faults.

Counts: 0 FIRM, 0 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-6:1": {"docs/courses/science-grade-6/s01.md": "a5dd2fad1806546b"}} -->
