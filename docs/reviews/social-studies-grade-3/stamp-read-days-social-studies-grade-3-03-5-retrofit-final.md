STATUS: PASS
Line: days social-studies-grade-3 65-68

Read days 65 to 68 in full against the 3.5 plan, s03.md fields 5 and 7, days.csv and items.csv. Days 69 to 71 are stretch C and were skipped. Day 65 (`writing`) has a Warm-up jot, a Together where each child marks a detail per record with a check, 16 minutes of solo drafting with conferring, Partners and an exit. Day 66 (`writing`) gives 30 minutes of solo revision, with the teacher's written check. The check fits one adult: 30 x 8 s = 4 min plus 1 to move. Day 67 is a Check day: 5 + 30 + 5 minutes, with eight prompts timed 3, 4, 3, 3, 4, 4, 3 and 6. Day 68 (`respond`): feedback with `Show: fingers`, four groups of 6 minutes, and a 10-minute solo redo that is the exit. lesson.py found one FAIL on d067.md, which I fixed. Days 66 and 68 also carry plan-data FAIL lines that only a CSV change can clear (see Data fixes).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u03-5/d067.md:135 | FIRM | mechanical | lesson.py: end items s03-Q9, Q9b, Q9c, Q10 and Q11 are not on the student page, so At home cannot say where they are (5 FAIL lines). | Fixed: added "**Q9 to Q11. Revised records** / Scored from your handed-in work. Write nothing here." with the five items, as d088.md does. The student page is now 348 words (cap 350). |
| courses/social-studies-grade-3/u03-5/d066.md:35 | SOFT | one-adult | Written check: 30 children x 8 s = 4 min for three marks each. It fits only if the teacher marks symbols, not words. This comes from the unit plan. | None in the day; the page already says + ~ ?. |
| data (days 66, 68) | SOFT | mechanical | plan.check FAIL: "day 66/68: no exit question in items.csv; shows names no exit of the day". The day pages do have exits every child answers (the final tally, P66e; the fresh redo, F68a to F68k). | Data fixes below. |

Counts: 1 FIRM (fixed), 2 SOFT. Per day: 65: 0 FIRM, 0 SOFT; 66: 0 FIRM, 2 SOFT (one is the data line); 67: 1 FIRM (fixed), 0 SOFT; 68: 0 FIRM, 1 SOFT (the data line).

Retrofit verdict per day:
- 65, writing: better. The claim is spoken, marked against both records and checked before drafting alone. The frame is withdrawn as planned.
- 66, writing: better. Cue, plan, revise and a written check give the scored revision a real basis.
- 67, check: same. It keeps the check shape. The fix only puts the judged records on the page.
- 68, respond: better. The sort is signaled, there are at most four groups, and every child does a parallel solo redo as the exit.

Items whose printed task or key changed: none (s03-Q9 to s03-Q11 were added to the day 67 student page as "write nothing here" lines; no stem or key changed).
Data fixes for the lead:
- items.csv s03-P66e: check practice to exit; days.csv day 66 shows: "Close the savings plan: final tally against the goal = s03-P66e s03-Q9 s03-Q9b s03-Q9c".
- items.csv s03-F68a to s03-F68k: check practice to exit; days.csv day 68 shows: "Respond to the end-of-unit assessment = s03-F68a s03-F68b s03-F68c s03-F68d s03-F68e s03-F68f s03-F68g s03-F68h s03-F68i s03-F68j s03-F68k" (or blank, as day 89 is, if Q1 to Q8 must stay named).
For the layer above: none
Checked / not checked:
- Checked: the section plan in full; every piece in the section folder; every day in full, in order; s03.md or s04.md (unit plan) fields that bear on these days; days.csv rows; items.csv rows for every item id named; sources.csv rows where a fact or credit is used; ENGINES.md, dayshape shape and DEFAULTS.md.
- Checked: per-part arithmetic for one adult and about 30 grade 3 children (exits collected and marked after class at 30 x 30 s = 15 min; small groups only while the rest have named solo work).
- Not checked: outside web pages behind sources.csv (not reopened; facts judged against sources.csv notes and the unit plan); the print layout (no Chrome, sides not counted); wrongs.csv rows beyond the keys printed in key pieces.
The read found 1 FIRM. Fixed and re-checked:
1. courses/social-studies-grade-3/u03-5/d067.md: added the Q9 to Q11 "revised records, write nothing here" block to the student page; lesson.py now shows 0 failures for d067 (348 words).
Checks after fixes: dayshape clean for these days. In lesson.py, d065 to d068 show 0 failures. plan.check still prints the CSV-only lines "day 66" and "day 68: no exit question in items.csv / shows names no exit of the day" (data fixes above).

<!-- read-hashes {"day:social-studies-grade-3:65": {"courses/social-studies-grade-3/u03-5/d065.md": "419db39255336ed7"}, "day:social-studies-grade-3:66": {"courses/social-studies-grade-3/u03-5/d066.md": "f23a405c1abdaf95"}, "day:social-studies-grade-3:67": {"courses/social-studies-grade-3/u03-5/d067.md": "e5cf7a0fdaf09412"}, "day:social-studies-grade-3:68": {"courses/social-studies-grade-3/u03-5/d068.md": "9d801e6ff581d91a"}} -->
