STATUS: PASS
Line: section math-kindergarten 5.4

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s05.md, section plan docs/courses/math-kindergarten/u05-4.md, and every day (d101, d102, d103) and piece in courses/math-kindergarten/u05-4/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u05-4/d101.md:46 | SOFT | engine | On your own 30 holds unit-scheduled conferences in place of the small group from the last exit; the repair group sits in Warm-up/short Together instead | Accept as unit design, or name the exit-flagged group in the 3-minute tower correction (line 40) explicitly |
| courses/math-kindergarten/u05-4/d102.md:48 | SOFT | engine | Same as day 101: conferences (10 children) replace the small group | As above; the repair already sits at line 22 |
| courses/math-kindergarten/u05-4/opener.md:48 | SOFT | other | 'Keep returns private until the whole roster has finished' can read as no comments to children 1-5 until day 103, but the plan returns their comments earlier | Write: 'Return each child's comments privately after that child's three answers; do not show comments to others until day 103.' |

Counts: 0 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none. Optional data note (not a fault): days.csv check_min still holds the copied pre-retrofit timings; the brief treats authored blocks as controlling, so no CSV change is required.
For the layer above:
- docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.
For the layers below: none (no day faults beyond the SOFT rows above)
Checks after fixes: clean
Checked / not checked:
- Checked: plan vs days parts and Show lines, item ids exist, keys vs items.csv and exit/practice pictures, error routing, one-adult timing, dayshape.py report and --plans (no line for these days/plans), lesson.py check (0 failures for these days).
- Not checked: teacher-key mirrors beyond spot checks (generated from items.csv); other sections; anything under docs/reviews, _scratch or history (out of scope).
The read found 0 FIRM. Fixed and re-checked: none
Memory: not consulted; nothing to add.

<!-- read-hashes {"section:math-kindergarten:5.4": {"courses/math-kindergarten/u05-4/exit-101.md": "945745f058794848", "courses/math-kindergarten/u05-4/exit-102.md": "877ecd8ea2a56df0", "courses/math-kindergarten/u05-4/key-teacher.md": "c7f8af1d934d22bc", "courses/math-kindergarten/u05-4/opener.md": "60962d6cc510457b", "courses/math-kindergarten/u05-4/partner-sheet.md": "9a31098f14ad6fae", "courses/math-kindergarten/u05-4/practice-101.md": "c30e97d15075dc40", "courses/math-kindergarten/u05-4/practice-102.md": "b155015bce2c2967", "courses/math-kindergarten/u05-4/record.md": "8f0c734028afc2d5", "courses/math-kindergarten/u05-4/revision.md": "85537e8f1a3dc9e6", "docs/courses/math-kindergarten/u05-4.md": "c180197b5f23fbab"}} -->
