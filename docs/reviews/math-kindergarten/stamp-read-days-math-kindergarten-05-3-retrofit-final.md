STATUS: PASS
Line: days math-kindergarten 97-100

Read cold every day file d097, d098, d099, d100 in full (all parts, Tomorrow, At home) with their pieces (exits, practice, retrieval, records, family, conference and response sheets) and the items.csv rows they cite, against ENGINES.md and section plan u05-3.md. No day has stretch C. Every day has Warm-up 5-10, Teach at most 8 without Show, Together with a closed Show: line, On your own of at least 12 minutes, Partners at most 9 and an every-child exit (check days excepted by engine). Verdict as found: no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u05-3/d098.md:36 | SOFT | timing | Together 10 runs about seven scanned board steps; little room for retries | Cut to five board steps; move the last two to the practice sheet in On your own (line 50) |

Counts: 0 FIRM, 1 SOFT (day 97: 0 FIRM, 0; day 98: 0 FIRM, 1 SOFT; day 99: 0 FIRM, 0; day 100: 0 FIRM, 0).
Retrofit verdict per day:
- 97: explicit engine, better: open-places frames shown on boards by all
- 98: explicit engine, better, though Together is dense
- 99: explicit engine, better
- 100: explicit engine, same: assessment day, engine kept with two board Shows and a paper exit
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

<!-- read-hashes {"day:math-kindergarten:100": {"courses/math-kindergarten/u05-3/d100.md": "ef0ae00641a9f1e9"}, "day:math-kindergarten:97": {"courses/math-kindergarten/u05-3/d097.md": "5d5d937f511bf176"}, "day:math-kindergarten:98": {"courses/math-kindergarten/u05-3/d098.md": "6c322dab87a5328f"}, "day:math-kindergarten:99": {"courses/math-kindergarten/u05-3/d099.md": "89c7cdee90223295"}} -->
