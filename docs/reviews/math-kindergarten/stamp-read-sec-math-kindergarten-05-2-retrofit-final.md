STATUS: PASS
Line: section math-kindergarten 5.2

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s05.md, section plan docs/courses/math-kindergarten/u05-2.md, and every day (d091, d092, d093, d094, d095, d096) and piece in courses/math-kindergarten/u05-2/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.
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

<!-- read-hashes {"section:math-kindergarten:5.2": {"courses/math-kindergarten/u05-2/exit-91.md": "01bae908dc2b5a0b", "courses/math-kindergarten/u05-2/exit-92.md": "b9992c6ab2db44fa", "courses/math-kindergarten/u05-2/exit-93.md": "4008a9953564e276", "courses/math-kindergarten/u05-2/exit-94.md": "777eacf568ea244b", "courses/math-kindergarten/u05-2/exit-95.md": "2f57812752bad825", "courses/math-kindergarten/u05-2/exit-96.md": "9bce59aaf5a96cb6", "courses/math-kindergarten/u05-2/key-teacher.md": "906b9ffa2d8fd6c1", "courses/math-kindergarten/u05-2/opener.md": "6e89c38ad50ef91c", "courses/math-kindergarten/u05-2/practice-91.md": "02916f705ecdf443", "courses/math-kindergarten/u05-2/practice-92.md": "b43f1582a6376abd", "courses/math-kindergarten/u05-2/practice-93.md": "86841247eb27ae9d", "courses/math-kindergarten/u05-2/practice-94.md": "6f9023fe8d62aa3d", "courses/math-kindergarten/u05-2/practice-95.md": "3965b99280671ed4", "courses/math-kindergarten/u05-2/practice-96.md": "520dc1e2a78685bc", "courses/math-kindergarten/u05-2/record.md": "493672772b1df18e", "docs/courses/math-kindergarten/u05-2.md": "d7ad88bbab88a3bb"}} -->
