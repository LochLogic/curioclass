STATUS: PASS
Line: section math-kindergarten 6.4

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s06.md, section plan docs/courses/math-kindergarten/u06-4.md, and every day (d116, d117, d118, d119) and piece in courses/math-kindergarten/u06-4/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u06-4/d116.md:52 | SOFT | timing | Reading 19 prompts to a conference child in about 3 minutes is tight | Allow 4 minutes per child for 6 children, or trim to the scored prompts |
| courses/math-kindergarten/u06-4/d116.md:62 | SOFT | ladder | F3 naming is rehearsed in Together before conferences (unit-plan design) | Use a different teen number in the Together model |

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

<!-- read-hashes {"section:math-kindergarten:6.4": {"courses/math-kindergarten/u06-4/conference-116.md": "170363b16cec02f5", "courses/math-kindergarten/u06-4/conference-117.md": "291b95bfb2f9d146", "courses/math-kindergarten/u06-4/conference-118.md": "47d137efb936e6e1", "courses/math-kindergarten/u06-4/counting-117.md": "c33c2a84e1008255", "courses/math-kindergarten/u06-4/exit-116.md": "f2a5e9edc4ac505d", "courses/math-kindergarten/u06-4/exit-117.md": "c2235339616153ec", "courses/math-kindergarten/u06-4/exit-118.md": "50342ecd98ff276a", "courses/math-kindergarten/u06-4/numeral-116.md": "570c0856f27d78da", "courses/math-kindergarten/u06-4/opener.md": "082ccb5d50a9c1e6", "courses/math-kindergarten/u06-4/practice-116.md": "e059cd44eeec1914", "courses/math-kindergarten/u06-4/practice-117.md": "e8ef551f10471458", "courses/math-kindergarten/u06-4/practice-118.md": "bcdfd1e843f9c04c", "courses/math-kindergarten/u06-4/record-119.md": "5012ac515f813f80", "courses/math-kindergarten/u06-4/teacher-key.md": "9de108c3772974c6", "courses/math-kindergarten/u06-4/teen-split-116.md": "34558bc7fb09cd86", "docs/courses/math-kindergarten/u06-4.md": "76cb2c6fcccb9689"}} -->
