STATUS: PASS
Line: unit science-grade-6 02 (trusted final read)

I read docs/courses/science-grade-6/s02.md in full against the frame (unit 2 row and teacher notes, seams, models carried, cross-subject), the scope and sequence (unit 2 section, coverage table rows for MS-PS3-4, MS-PS3-5 and MS-PS3-3), days.csv days 18 to 51 including tools, supplies and safety, source-map.csv for 6.2, and progression rows s6-particle-temperature and s6-insulator-design. Several things agree with the layers above:
- Day span, sections, kinds (11 understanding, 20 application, 3 check), codes, retrievals on days 18, 19 and 22, the day 51 readiness item for unit 3, and the summary bridge (40 minutes on day 22, 10 on day 49).
- The 40 degrees Celsius teacher-only water rule, goggles, and no glass.
- The minutes on days 29 and 30, 43 and 44, 48 and 49, and 50 and 51.

The thermal data are plausible, and the cart record (3, 0 to 1, 2) conserves momentum. As found, there were two FIRMs. First, days.csv day 51 ("Assess an unseen container ...") and the scope ("an unseen container case"; coverage: MS-PS3-3 "day 51 transfer and rationale") require a transfer item for the design expectation. The plan scored MS-PS3-3 only from the student's own portfolio, and line 28 referred to an "E1 container" that does not exist (E1 is a drying rack). Second, the frame requires that build-and-test evidence be marked still due if only records are available, but the plan's blanket no-kit path let records stand in for the design days. Both are fixed. Verdict as found: FAIL. After fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:28, 83, 90 to 94 | FIRM | missing assessed part; contradicts days.csv and scope | Day 51 had no unseen-container transfer for MS-PS3-3, and line 28 named an "E1 container". | Done: added item E4 (picnic carrier, one feature's transfer route plus a fair test against an unmodified carrier, 2 points, 4 minutes on day 50 and 4 of revision on day 51), with key, wrong answers and samples. E1 and E2 revision cut to 12 and 10 minutes so day 51 stays at 30. Points line now reads 18 of 22. Line 28 now reads "E4's container, E1's rack". |
| s02.md:81 | FIRM | frame control missing | No statement that the build-and-test evidence is still due on a records-only path. | Done: added "If only records are available, the build-and-test evidence (E3) is marked still due, never scored from records (frame)." |
| s02.md:90 | SOFT | data | At equal input with negligible losses, doubling the water mass should give a 2.5-degree rise, not 3. This is acceptable as a rounded reading. | Use 20 to 22.5, or say the readings are rounded to whole degrees. |
| s02.md:90 | SOFT | item shape | E1 bundles planning, interpretation, prediction and explanation; "Wrong: ... H" is not elicited by the item. | Drop H from E1. |
| s02.md:98 | SOFT | error letter | "A's motion energy disappeared" is filed under B, whose text is about a cooling sample. | Widen B's text to "energy disappears when a sample cools or an object slows". |
| s02.md:187 | SOFT | safety wording | The day 42 row omits days.csv's "no tasting or flame" (line 181 covers tasting only for other days). | Add "no tasting or flame". |
| s02.md:185 | SOFT | expected result | A battery lamp may warm 100 milliliters of water by well under a degree in the time available, so the day 32 light and dark difference may not show. | Use the no-kit records or a sunny window; see the layer above. |
| s02.md:173 | SOFT | teacher time | 45 minutes of feedback after each of five days, plus about 90 minutes of scoring, is heavy for a teacher with no prep time. | Consider checklist feedback. |

Counts: 2 FIRM, 6 SOFT.

For the layer above: data/plans/science-grade-6/days.csv day 32 supplies: add "or a sunny window (never look at the sun)" beside "battery lamp". A battery lamp gives too little absorbed energy for a clear temperature difference in 100 milliliters within a class period. Source to check: the base lesson 8 light source.

For the layers below:
- Sections 2.7, 50 and 51 pages: add item E4 and the new minutes (E1 14 then 12, E2 12 then 10, E3 4, E4 4 then 4).
- The day 48 and 49 pages: state that the records-only path leaves E3 still due.

Checked:
- Day span, sections, kinds and codes against days.csv; retrievals and the readiness item for unit 3.
- Safety: water at 40 degrees Celsius or cooler, teacher-dispensed; goggles; no glass; oil disposal; dye; counters; lamp.
- Storyline: lids and matter, then light, particles, collisions, then design; revisions on days 24, 27, 31, 36, 41 and 49.
- Every item and exit key solved cold; point totals (8, 8, 4, 2); minutes on every assessment day.
- The 6.2 source-map minutes against the plan's day splits.
- Returns to units 3 to 5 against days.csv.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md field 5: added item E4 (unseen container, MS-PS3-3 transfer) with key and samples; rebalanced E1 and E2 revision minutes; updated line 28, line 83 and the points line.
2. s02.md line 81: records-only path marks the E3 build-and-test evidence still due.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-6:2": {"docs/courses/science-grade-6/s02.md": "04c498503f0732f4"}} -->
