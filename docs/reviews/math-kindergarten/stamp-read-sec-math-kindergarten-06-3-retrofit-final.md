STATUS: PASS
Line: section math-kindergarten 6.3

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s06.md, section plan docs/courses/math-kindergarten/u06-3.md, and every day (d112, d113, d114, d115) and piece in courses/math-kindergarten/u06-3/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u06-3/d115.md:34 | SOFT | ladder | F1 prompts are read in Together well before the independent F1 work, so the conference answer is partly rehearsed (unit-plan design) | Keep the Together model on a different teen number than the F1 cards |
| courses/math-kindergarten/u06-3/d115.md:52 | SOFT | engine | Conferences (8 children) take the On your own slot of the exit-flagged small group | Accept as unit design; repair already sits in Warm-up at line 22 |

Counts: 0 FIRM, 2 SOFT.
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

<!-- read-hashes {"section:math-kindergarten:6.3": {"courses/math-kindergarten/u06-3/conference-115.md": "a6aac5011a3f9186", "courses/math-kindergarten/u06-3/equation-114.md": "567f1d75c2a092db", "courses/math-kindergarten/u06-3/exit-112.md": "17145b87925fff94", "courses/math-kindergarten/u06-3/exit-113.md": "271bb9e36d6fc4a3", "courses/math-kindergarten/u06-3/exit-114.md": "f3d77f769763b64b", "courses/math-kindergarten/u06-3/exit-115.md": "b5b4e1a8b62aaed9", "courses/math-kindergarten/u06-3/numeral-115.md": "9346199279caee3c", "courses/math-kindergarten/u06-3/opener.md": "71bfdcec3fcad9ef", "courses/math-kindergarten/u06-3/practice-112.md": "8e9ab56af137e5d9", "courses/math-kindergarten/u06-3/practice-113.md": "365c115075d3faaf", "courses/math-kindergarten/u06-3/practice-114.md": "30c21dc0a97b6a9a", "courses/math-kindergarten/u06-3/practice-115.md": "5853a29830ab2781", "courses/math-kindergarten/u06-3/teacher-key.md": "38b765a3e390a979", "courses/math-kindergarten/u06-3/teen-compose-115.md": "8ac935efb5316aef", "docs/courses/math-kindergarten/u06-3.md": "8f9cd8f479b2933c"}} -->
