STATUS: PASS
Line: days math-kindergarten 101-103

Read cold every day file d101, d102, d103 in full (all parts, Tomorrow, At home) with their pieces (exits, practice, retrieval, records, family, conference and response sheets) and the items.csv rows they cite, against ENGINES.md and section plan u05-4.md. No day has stretch C. Every day has Warm-up 5-10, Teach at most 8 without Show, Together with a closed Show: line, On your own of at least 12 minutes, Partners at most 9 and an every-child exit (check days excepted by engine). Verdict as found: no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u05-4/d101.md:46 | SOFT | engine | On your own 30 holds unit-scheduled conferences in place of the small group from the last exit; the repair group sits in Warm-up/short Together instead | Accept as unit design, or name the exit-flagged group in the 3-minute tower correction (line 40) explicitly |
| courses/math-kindergarten/u05-4/d102.md:48 | SOFT | engine | Same as day 101: conferences (10 children) replace the small group | As above; the repair already sits at line 22 |
| courses/math-kindergarten/u05-4/opener.md:48 | SOFT | other | 'Keep returns private until the whole roster has finished' can read as no comments to children 1-5 until day 103, but the plan returns their comments earlier | Write: 'Return each child's comments privately after that child's three answers; do not show comments to others until day 103.' |

Counts: 0 FIRM, 3 SOFT (day 101: 0 FIRM, 1 SOFT; day 102: 0 FIRM, 1 SOFT; day 103: 0 FIRM, 0).
Retrofit verdict per day:
- 101: explicit engine, same: conference day; engine parts kept, every-child exit
- 102: explicit engine, same: conference day
- 103: explicit engine, same: check day (check engine; no I1/I2/exit by design)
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

<!-- read-hashes {"day:math-kindergarten:101": {"courses/math-kindergarten/u05-4/d101.md": "00f892c99362fcfb"}, "day:math-kindergarten:102": {"courses/math-kindergarten/u05-4/d102.md": "0ff851be64cd7f93"}, "day:math-kindergarten:103": {"courses/math-kindergarten/u05-4/d103.md": "92fed9a8f3fc7dd8"}} -->
