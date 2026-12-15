STATUS: PASS
Line: days math-kindergarten 87-90

Read cold every day file d087, d088, d089, d090 in full (all parts, Tomorrow, At home) with their pieces (exits, practice, retrieval, records, family, conference and response sheets) and the items.csv rows they cite, against ENGINES.md and section plan u05-1.md. No day has stretch C. Every day has Warm-up 5-10, Teach at most 8 without Show, Together with a closed Show: line, On your own of at least 12 minutes, Partners at most 9 and an every-child exit (check days excepted by engine). Verdict as found: no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u05-1/d087.md:22 | SOFT | timing | Warm-up 5 carries the count, count-on, the D82 correction and a model of join and removal; tight for a K room | Move the join/removal model to the start of Teach (line 26) and keep Warm-up to count plus D82 correction |
| courses/math-kindergarten/u05-1/d087.md:40 | SOFT | timing | Together 8 carries the sign, zero/one/two/four splits, the B fix and the train demo | Drop the train demo to Partners (line 60) where the game uses it |
| courses/math-kindergarten/u05-1/d090.md:48 | SOFT | other | 'Use the last two minutes of round two for the practice sheet' is hard to parse: it reads as if the sheet interrupts the round | Write: 'After round two, give two minutes to the practice sheet.' |

Counts: 0 FIRM, 3 SOFT (day 87: 0 FIRM, 2 SOFT; day 88: 0 FIRM, 0; day 89: 0 FIRM, 0; day 90: 0 FIRM, 1 SOFT).
Retrofit verdict per day:
- 87: explicit engine, better: every child splits six on two mats and is seen on paper; denser than ideal
- 88: explicit engine, better: dot records and a paper exit for all
- 89: explicit engine, better: scan-and-retry in Together catches order errors (4/5 vs 5/4)
- 90: explicit engine, better: grouped On your own from exit-89, clear Tomorrow
Items whose printed task or key changed: none
Data fixes for the lead: none. Optional data note (not a fault): days.csv check_min still holds the copied pre-retrofit timings; the brief treats authored blocks as controlling, so no CSV change is required.
For the layer above:
- docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.
Checks after fixes: clean
Checked / not checked:
- Checked: lesson.py check (0 failures each day, 60 min, at home 30 min, word limits), dayshape.py (no line), parts vs plan, keys vs exit/practice pictures, one-adult arithmetic, I1-I4 per day.
- Not checked: printed layout beyond SVG summaries; teacher-key mirrors in full.
The read found 0 FIRM. Fixed and re-checked: none
Memory: not consulted; nothing to add.

<!-- read-hashes {"day:math-kindergarten:87": {"courses/math-kindergarten/u05-1/d087.md": "3d5cf73bd1da1623"}, "day:math-kindergarten:88": {"courses/math-kindergarten/u05-1/d088.md": "fc6470fc2d13f642"}, "day:math-kindergarten:89": {"courses/math-kindergarten/u05-1/d089.md": "60dd9e970767e322"}, "day:math-kindergarten:90": {"courses/math-kindergarten/u05-1/d090.md": "2a121cc59225afc9"}} -->
