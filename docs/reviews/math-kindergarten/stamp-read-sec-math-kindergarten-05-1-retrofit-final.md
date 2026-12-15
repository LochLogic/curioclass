STATUS: PASS
Line: section math-kindergarten 5.1

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s05.md, section plan docs/courses/math-kindergarten/u05-1.md, and every day (d087, d088, d089, d090) and piece in courses/math-kindergarten/u05-1/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u05-1/d087.md:22 | SOFT | timing | Warm-up 5 carries the count, count-on, the D82 correction and a model of join and removal; tight for a K room | Move the join/removal model to the start of Teach (line 26) and keep Warm-up to count plus D82 correction |
| courses/math-kindergarten/u05-1/d087.md:40 | SOFT | timing | Together 8 carries the sign, zero/one/two/four splits, the B fix and the train demo | Drop the train demo to Partners (line 60) where the game uses it |
| courses/math-kindergarten/u05-1/d090.md:48 | SOFT | other | 'Use the last two minutes of round two for the practice sheet' is hard to parse: it reads as if the sheet interrupts the round | Write: 'After round two, give two minutes to the practice sheet.' |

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

<!-- read-hashes {"section:math-kindergarten:5.1": {"courses/math-kindergarten/u05-1/exit-87.md": "8eb8d633331d1db1", "courses/math-kindergarten/u05-1/exit-88.md": "a217b513bffb4fc7", "courses/math-kindergarten/u05-1/exit-89.md": "6e4d1faadc5eed2e", "courses/math-kindergarten/u05-1/exit-90.md": "e84f85885230f7b7", "courses/math-kindergarten/u05-1/family.md": "a159cc2417a2fa9e", "courses/math-kindergarten/u05-1/game-cards.md": "3644eaa344683b0e", "courses/math-kindergarten/u05-1/key-teacher.md": "30a4cc37b0d5a7b5", "courses/math-kindergarten/u05-1/my-changes.md": "837202a1ab443ce8", "courses/math-kindergarten/u05-1/opener.md": "c3b5a08829437842", "courses/math-kindergarten/u05-1/part-mats.md": "2bcb6f788756d26d", "courses/math-kindergarten/u05-1/practice-87.md": "68e67c70d04a4bb9", "courses/math-kindergarten/u05-1/practice-88.md": "19d08da8e8bf6553", "courses/math-kindergarten/u05-1/practice-89.md": "9ade70eaaa2060d2", "courses/math-kindergarten/u05-1/practice-90.md": "1bb9edb598416164", "courses/math-kindergarten/u05-1/record.md": "42ac33acf31a1830", "courses/math-kindergarten/u05-1/retrieval.md": "4f557bc25430e7bb", "courses/math-kindergarten/u05-1/teacher-key.md": "49ac4912c5d62b7c", "docs/courses/math-kindergarten/u05-1.md": "fcc72e313c13cdf7"}} -->
