STATUS: PASS
Line: days social-studies-grade-5 1-2

Split (2026-12-20): this report covers days 1-2 only. Day 3 stays held: its open daycheck lines are a writing or scope gap queued by the lead for a Codex write after the burn (lead-post-burn-2026-12-19.md), not a fault in days 1-2. The report body below covers the whole range as read.

Read plan docs/courses/social-studies-grade-5/u01-1.md, d001-d003, pieces cold, without reviews, earlier reports or git. Content and keys agree with the unit plan and CSV items; no item printed stem, picture or key was changed. The FIRM faults were engine shape (Warm-up retrieval, Show line with teacher move, On your own floor, role-word part names) plus word-cap and ledger-review issues introduced and fixed while rewriting. The remaining check FAILs are data-layer only (listed below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d001.md | FIRM | engine | Day 1 had no Warm-up of real retrieval, no Show line with a teacher move, and On your own below the 10-minute floor; part names lacked role words. | Rewrote The day: 5 Warm-up Retrieve (jot), 8 Teach, 10 Together (mark the page), 10 On your own, 7 Exit; question board marked (grade 4) review. |
| d002.md | FIRM | engine | Same I1/I2/I3 gaps; Return was one 10-minute part. | 5 Warm-up fresh retry (jot), 5 Teach priority (boards), 6 Teach, 5 Together, 3 Partners, 10 On your own, 6 Exit; day 2 tickets kept for day 3 hand-back. |
| d003.md | FIRM | engine | Same I1/I2/I3 gaps; timeline wording taught as new. | Same template; '(grade 4)' added to the timeline review; day 2 tickets named in the repair part. |

Counts: 3 FIRM, 0 SOFT

Items whose printed task or key changed: none

Data fixes for the lead: days.csv opens_min/opens for days 1-3 now 18 (Teach 8 + Together 10), 11 (5+6), 12 (5+7) with opens naming the new parts. items.csv: s01-X3b (practice) should be check=exit for day 3; s01-X1b likewise (day 1 Exit box). Day 14 and materials.csv row 32 lines belong to 1.4.

For the layer above: ENGINES gives a Warm-up one repair of at most 5 minutes while handbacks.csv and the unit plan give each Return 10 minutes; resolved as Warm-up fresh retry (5) plus Teach priority explanation (5), retry first (reverse of the handbacks note). handbacks.csv where='Return' now matches the 5-minute Warm-up part first; split the row.

Checked / not checked: daycheck, dayshape triage, unitplan check; one-adult arithmetic (30 children, 45 s turns, 30 s marking after class) shown on each day. Not checked: live source pages that returned 403.

The read found 3 FIRM. Fixed and re-checked: (1) d001.md; (2) d002.md; (3) d003.md

Checks after fixes: unitplan PASS for the section plan; daycheck leaves only CSV-owned FAIL lines (opens_min, items.csv exit types, day 14 rows, materials row 32).

Re-check after data pass (2026-12-20): Open daycheck FAIL: day 3 `shows` names s01-X3b, which is neither an exit of day 3 nor a unit 1 end item. I read d003.md: X3b is the covered Exit box on the student page, revealed in the 6-minute Exit ticket with X3 and answered alone, so it is meant as part of the day's exit check, and it is a practice row by design (an exit row may not print on the student page). I left it in `shows`, as the instruction allows; it needs the lead's choice (make it an exit row on the half slip, or let the script accept it). The days 1 to 3 opens and opens_min changes were checked against the pages and agree.

<!-- read-hashes {"day:social-studies-grade-5:1": {"courses/social-studies-grade-5/u01-1/d001.md": "24b4b77e87ee683c"}, "day:social-studies-grade-5:2": {"courses/social-studies-grade-5/u01-1/d002.md": "88eec52a21127477"}} -->
