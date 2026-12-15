STATUS: PASS
Line: section math-kindergarten 6.2

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s06.md, section plan docs/courses/math-kindergarten/u06-2.md, and every day (d108, d109, d110, d111) and piece in courses/math-kindergarten/u06-2/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u06-2/d109.md:36 | SOFT | timing | 'Show: mark the page' asks the adult to scan 30 pages per step; tight inside Together 10 | Limit to two marked steps, or scan by table |

Counts: 0 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none. Optional data note (not a fault): days.csv check_min still holds the copied pre-retrofit timings; the brief treats authored blocks as controlling, so no CSV change is required.
For the layer above:
- docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.
For the layers below: none (no day faults beyond the SOFT rows above)
Checks after fixes: clean
Checked / not checked:
- Checked: plan vs days parts and Show lines, item ids exist, keys vs items.csv and exit/practice pictures, error routing, one-adult timing, dayshape.py report and --plans (no line for these days/plans), lesson.py check (0 failures for these days).
- Not checked: teacher-key mirrors beyond spot checks (generated from items.csv); other sections; anything under docs/reviews, _scratch or history (out of scope).
The read found 0 FIRM. Fixed and re-checked: none
Memory: not consulted; nothing to add.

<!-- read-hashes {"section:math-kindergarten:6.2": {"courses/math-kindergarten/u06-2/exit-108.md": "3b28c21168b6018e", "courses/math-kindergarten/u06-2/exit-109.md": "4068427acc2540ce", "courses/math-kindergarten/u06-2/exit-110.md": "174ff58b9d60cf32", "courses/math-kindergarten/u06-2/exit-111.md": "384f347314790aab", "courses/math-kindergarten/u06-2/opener.md": "abcac572436de6f7", "courses/math-kindergarten/u06-2/practice-108.md": "0ba1e3de8afa9184", "courses/math-kindergarten/u06-2/practice-109.md": "d1a49a0f3c7e5617", "courses/math-kindergarten/u06-2/practice-110.md": "2f4d6d868c98446b", "courses/math-kindergarten/u06-2/practice-111.md": "9c2b48206d9a6c0b", "courses/math-kindergarten/u06-2/teacher-key.md": "9f4398c86294bd83", "docs/courses/math-kindergarten/u06-2.md": "b034ea6f55cbbf64"}} -->
