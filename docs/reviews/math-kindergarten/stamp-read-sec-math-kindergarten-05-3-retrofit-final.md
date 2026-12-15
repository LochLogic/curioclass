STATUS: PASS
Line: section math-kindergarten 5.3

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s05.md, section plan docs/courses/math-kindergarten/u05-3.md, and every day (d097, d098, d099, d100) and piece in courses/math-kindergarten/u05-3/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u05-3/d098.md:36 | SOFT | timing | Together 10 runs about seven scanned board steps; little room for retries | Cut to five board steps; move the last two to the practice sheet in On your own (line 50) |

Counts: 0 FIRM, 1 SOFT.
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

<!-- read-hashes {"section:math-kindergarten:5.3": {"courses/math-kindergarten/u05-3/assessment-100.md": "51bf25327f8094fd", "courses/math-kindergarten/u05-3/exit-100.md": "f57298eab3111f38", "courses/math-kindergarten/u05-3/exit-97.md": "31f7b6957b199c20", "courses/math-kindergarten/u05-3/exit-98.md": "98576bb4edaeca11", "courses/math-kindergarten/u05-3/exit-99.md": "787c5c7b6f3d6b8e", "courses/math-kindergarten/u05-3/key-teacher.md": "859ea997b8d0b3a3", "courses/math-kindergarten/u05-3/opener.md": "0cbf6c6f953b42cf", "courses/math-kindergarten/u05-3/portfolio-100.md": "0890b33f1832d49c", "courses/math-kindergarten/u05-3/portfolio-99.md": "189baa9352b0f370", "courses/math-kindergarten/u05-3/portfolio-equation.md": "0890b33f1832d49c", "courses/math-kindergarten/u05-3/practice-100.md": "5c948c8589271731", "courses/math-kindergarten/u05-3/practice-97.md": "20a9c4ed73bd8bad", "courses/math-kindergarten/u05-3/practice-98.md": "20ff82c47c648af0", "courses/math-kindergarten/u05-3/practice-99.md": "affd18c46dfeed1b", "courses/math-kindergarten/u05-3/record.md": "77113a8cb857e85f", "courses/math-kindergarten/u05-3/story-record.md": "099deeff6e5eb839", "docs/courses/math-kindergarten/u05-3.md": "babd132c68c7dfcd"}} -->
