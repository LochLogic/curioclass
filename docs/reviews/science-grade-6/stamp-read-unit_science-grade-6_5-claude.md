STATUS: PASS
Line: delta unit:science-grade-6:5
RIPPLE: yes

Parent diff. Unit 5 owns days 116 to 135. Goals, codes and notes are unchanged, and the s05.md day list still matches them. Changed parent lines it leans on: retrieves on day 116 (s4-hazard-solutions; s5-design-test) and day 128 (s4-information-codes; s5-design-test). Both match the retrieval table rows at s05.md:53-54. Assess = observe on days 133 and 134. The plan already drafts Item 2 (MS-PS4-3) on 133, scores its revision after class on 134 and reuses it on 135, and MS-ESS3-2 is named in an item row. But day 134 also carries ~MS-ETS1-1 and ~MS-ETS1-2, and field 5 had no item row naming them. scripts/unitplan.py check failed: "observation day 134: no item row names ~MS-ETS1-1 / ~MS-ETS1-2 in its code cell". That is a FIRM: the plan does not account for an assessment record its parent now marks. I fixed it with one observation row built from what the plan already keeps ("Engineering evidence, formative only": the 124 criteria sheet and the 134 comparison record, judged on the same three checks).

Own diff (plan-fix job 012, s05.md since its last full read), judged against the plan as it stands, including the added row. Every change checks out:
- Readiness items: they are now split into 1a to 1c and 2a to 2b. The keys and minutes are unchanged.
- Item 1 minutes: they now read 12 + 8 + 8 + 4 + 3 = 35, matching the 35 minutes, and 35 + 15 response fills the 50-minute day. The 3-minute pulse-storage question is unscored, which agrees with "Record the brief signal transfer for feedback; it is unscored" and with the days.csv day 135 transfer prompt.
- Item 1 look-fors: they still count 18.
- Item 1 packet: it now states "The sensor detects after onset. The buoy passes the reading on." This supports the look-fors "distinguish post-event detection from prediction" and "trace the warning chain", and the Meets sample's "detects an event already underway".
- Day 119 exit: the swapped-bar copy of B (1, 5, 9 becomes 1, 9, 5) does put five days in the top interval and nine in the middle, so the key is right.
- Days 123, 129 and 132 exits: they match their goal-map rows and days.csv goals. On day 132 the timestamps (09:00 forecast, 10:05 gauge, 10:10 delivery, gate locked all morning) support the key's chain and its consequence.
- Goal map rows 118, 122, 127 and 132: they agree with days.csv goals. Row 127's "sensor detection and buoy relay" now agrees with the Item 1 packet and error C.
- Error B wording: fine.
- Style: no em dashes, no product names, US spelling.

No stale copies of the old wording turned up in the u05-*.md section plans. unitplan.py check science-grade-6: every file passes (40 PASS, 0 FAIL). Verdict across both diffs: PASS after the one fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-6/s05.md:64 | FIRM (fixed) | contradicts layer above | Day 134 is now assess = observe for MS-ESS3-2, MS-PS4-3, ~MS-ETS1-1 and ~MS-ETS1-2. Field 5 had no item row naming the two engineering codes, so the gate check failed. | Added the day 134 observation row shown below. |
| docs/courses/science-grade-6/s05.md:62 | SOFT | completeness | Item 1 now names "a separate unscored pulse-storage question (3)", but the packet gives no wording or answer for it. The Meets sample has no pulse content. It is unscored, so no child loses points. | In the packet, add one sentence of question text (for example: the relay lost power; does a pulse message saved at the warning center stay readable, and why?) with a one-line answer. |

Counts: 1 FIRM (fixed), 1 SOFT.
Fixed and re-checked: docs/courses/science-grade-6/s05.md, new line 64 after the day 135 MS-PS4-3 row (old: no line). New: "| 134 | ~MS-ETS1-1; ~MS-ETS1-2 | Define measurable criteria and constraints, then judge options against the same criteria. | Observation record, zero new minutes: the criteria sheet from 124 and the day 134 comparison of preparedness options. After class, note for each child whether criteria are measurable, constraints include people and environment, and every option is judged against the same criteria. Formative evidence for the named engineering starts only; no points and no error letter. | section 5.5 |". unitplan.py check science-grade-6: all PASS. Nothing in the own diff needed a fix.
For the layer above: none. RIPPLE: these sections lean on changed lines:
- 5.1: readiness items 1a to 1c and 2a to 2b, repaired on day 117; the day 119 exit; goal-map row 118.
- 5.2: the day 123 exit; goal-map row 122; error B's repair on 123.
- 5.3: the day 129 exit; goal-map row 127 (sensor detection, buoy relay).
- 5.4: the day 132 exit and goal-map row 132.
- 5.5: the Item 1 minute split and packet sentences on 135, and the new day 134 engineering observation row.

Their section plans and day pages should carry the new wording.

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-6:5": {"docs/courses/science-grade-6/s05.md": "8b6274c7e42f3fb8"}} -->
