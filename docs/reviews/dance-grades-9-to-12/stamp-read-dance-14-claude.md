STATUS: PASS
Line: delta unit:dance-grades-9-to-12:14
RIPPLE: none

Own diff: empty.
Parent diff as given: the whole of data/plans/dance-grades-9-to-12/days.csv (@@ -0,0 +1,641), because the stamp kept only the plan hash. So the plan was checked against the current days.csv in full for its own unit, and against the known recent parent changes (days 170, 210, 356, 360, 362, 379, 467, 587 to 595; S&S units 8, 12, 15, 16, 18).

What touches this plan: s14.md:30 says refined dances "enter Unit 15 concerts (days 467, 471 to 472)". Day 467 now also carries 15 students' 90-second led turns for the day 470 look-for, and the short path merges 467+468+469; the row is still "Rehearsal of unit 14's refined dances in both venues", with the fallback for a class that left out unit 14, so the handoff holds. Day list matches days.csv rows 403 to 442 verbatim (script check); retrieval day 404 and assessment days 416, 437, 438, 439 agree; unitplan.py check passes.

FIRM: none.
SOFT: s14.md:30 calls day 467 a concert day; it is the rehearsal before the concerts (471, 472). Write "enter Unit 15's rehearsal (day 467) and concerts (days 471 to 472)". Optional.

<!-- read-kind delta -->
<!-- read-hashes {"unit:dance-grades-9-to-12:14": {"docs/courses/dance-grades-9-to-12/s14.md": "8544adef14e91c73"}} -->
