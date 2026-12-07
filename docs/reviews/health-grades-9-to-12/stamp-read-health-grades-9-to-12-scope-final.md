STATUS: PASS
Line: ss health-grades-9-to-12 (trusted final read)

I read docs/courses/health-grades-9-to-12/scope-and-sequence.md in full and every row of data/plans/health-grades-9-to-12/days.csv (scope columns only). I judged them against the green frame (frame.md, the frames.csv and course-list.csv rows), the 28 grade 9 rows of data/progressions/health.csv, and the health context pages. The structure holds. The 21 units match the frame's order, names and day counts (4, 4, 3, 4, 3, 4, 4, 4, 4, 4, 4, 4, 3, 3, 4, 2, 4, 4, 4, 3, 3). The course-level days are 35/36 and 79/80. All ten goal slots are on the frame's days and weeks. The readiness checks are on days 36 and 51. All 54 owned indicators are taught before their unit's end check, and no code is assessed before it is taught. The read found five FIRM faults: (1) unit 9's teamwork record was split across a teaching day, against the frame; (2) unit 16 had no first self-check; (3) the food-free station control was missing from unit 14; (4) the sensitive units listed plain codes where the progression marks them `~`; (5) the page claimed every day names its HECAT outcomes, which was false, and unit 10 lacked MEH.HBO8. All five are fixed in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:36, :176; days.csv days 33, 34 | FIRM | contradicts frame | The frame records unit 9's teamwork and negotiation moves "team by team on the check day" (only units 8, 10 and 12 split a record across the last two days). The scope listed unit 9 as a spoken unit, and day 33 recorded half the teams. | Scope line 36 now reads "(8, 10 and 12)" and adds the frame's unit 9 sentence. Line 176 now says the record is taken team by team on check day 34. Day 33 note: the first-half record sentence is removed. Day 34 goal: "each team plans ... while the teacher records, team by team, each student's ...". Day 34 note: "covers every student on this day, team by team". |
| days.csv day 59 (unit 16) | FIRM | frame control missing; scope vs days | The frame has students self-rate "twice a unit", and the scope says the first self-check is named on an earlier day's note. Unit 16 had only the check-day self-check. | Day 59 note: added "Self-check 1 at the close." |
| days.csv day 53; scope-and-sequence.md:214 | FIRM | safety/sensitivity control | The frame (unit 14) and progression row g9-fn-habits-groups require "a food-free station is always open for a student who does not handle food". Neither home named it, so a student who does not handle food had no route to the per-student doing record. | Day 53 note and the scope's unit 14 paragraph now name the food-free station. |
| days.csv days 69, 71 to 78 | FIRM | standard codes misused | The progression rows for units 19 to 21 carry `~NHES.S4.12.4; ~NHES.S3.12.1`, `~NHES.S4.12.4; ~NHES.S4.12.6` and `~NHES.S4.12.3; ~NHES.S4.12.10` (they own nothing). days.csv listed these as plain codes, including on `end` check days, which reads as completion. | The codes on these days are now prefixed `~`. The scope's day-kinds paragraph says the sensitive units list practiced codes as `~` partial codes. |
| scope-and-sequence.md:110; days.csv day 38 | FIRM | scope vs days.csv | The scope said "Every day names its behavior outcomes (HECAT) in the note", but 36 days name none. Unit 10's MEH.HBO8 (frame, unit 10 Serves column) was named on no day. | The scope now says "Each unit names its behavior outcomes (HECAT) across its day notes, and every day ties to its unit's." Day 38 note: added "HECAT.MEH.HBO8." |
| days.csv day 49 | SOFT | retrieves column | The note and the scope's same-term sentence (line 76) say unit 11's decision steps return in unit 13, but `retrieves` lacks g9-t-decision-views-process. | Not applied (not a line already edited). |
| scope-and-sequence.md:350-368 | SOFT | precision | "The course-level checks keep their weeks if the fold-ins come before them" is loose. Six fold-ins before day 35 move the mid-course check earlier in course days. | Accepted. |
| scope-and-sequence.md:371-376 | SOFT | minutes | In the grade 10 to 12 path, readiness checks land on full check days (15, 18, 22 and others). "Giving the 10 minutes from its own unit" means a 30-minute sitting, but the page does not say so. | Accepted. |
| days.csv day 74 | SOFT | wording | "Stay out of harm as a bystander" is looser than the frame's "how not to take part (a bystander line)". | Accepted. |

Counts: 5 FIRM, 4 SOFT.

For the layer above: none

For the layers below: The unit 9 plan and days, when written, must take the whole teamwork record on day 34, not split it with day 33. The unit 14 station day must lay out the food-free station. The unit 16 day 1 plan needs its first self-check.

Checked:
- Units, spans and weeks match the frame. Days 1 to 80 run with no gaps, and school_day equals day on every row. Every week follows week = (day - 1) // 5 + 1. The 21 end checks fall in the weeks listed in scope lines 18 to 22.
- Kinds: Understanding 51, Fluency 2 (38, 77), Application 2 (71, 74), Check 23, Respond 2. All five kinds are valid.
- Goal slots fall on days 6, 11, 16, 21, 26, 31, 37, 41, 46 and 54 (weeks 2 to 11), each with the step the scope names.
- Minutes add up: slot or readiness 10 + sitting 30 + self-check 5 = 45 on days 11, 26, 51 and 54. Day 15 is a 40-minute sitting plus a 5-minute self-check. In the 40-minute path, days 51 and 54 keep a 25-minute sitting.
- All 54 owned indicators exist in nhes-2024.txt and are taught before their own unit's end check. All 28 grade 9 rows are placed. 21 codes are sampled at course level and 33 are not, which matches the scope's list. The mid-course and end-of-course codes match the frame's check table.
- Retrievals and readiness: every grade 8 row opens on the day the scope table names. g7-s-online-boundaries and g6-fn-eating-patterns get readiness checks on days 36 and 51. g7-phw-living-with-conditions is a retrieval on day 17. The ELA RI.8.8 and W.8.1 retrievals are on days 20 and 63.
- Card withdrawn on each unit's last teaching day. Each unit now has both self-checks. Every unit ends on its end-of-unit check. The spoken records for units 8, 10 and 12 run across the last two days.
- The family note goes home on day 59, two weeks before day 69. The leave-out extensions match the frame: units 19 and 20 extend unit 10, and unit 21 extends unit 8.
- Sensitive and safety controls match the frame and progression: disclosure steps, safe messaging, no student plays a person who pressures, scripts only, no products, the no-sink path, allergies checked, no knives.
- HECAT coverage map matches the frame's Serves columns.
- Facts: the 2025 YRBS activity figure (25%, from the frame, opened by the Codex read). Naloxone nasal spray sold over the counter since 2023. 988 by call, text or chat. SAMHSA toolkit 2012. A search confirms 2025 National Youth Tobacco Survey findings were released.
- `python -X utf8 scripts/sequence.py check health-grades-9-to-12`: 0 failures. `scripts/frame.py check`: health-grades-9-to-12 0 failures (notes: 21 units, 80 days).

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. Unit 9 record moved to the check day only: scope lines 36 and 176; days.csv days 33 and 34.
2. Unit 16 first self-check: days.csv day 59 note.
3. Food-free station: days.csv day 53 note; scope unit 14 paragraph.
4. Sensitive-unit codes marked `~`: days.csv days 69 and 71 to 78; scope day-kinds paragraph.
5. HECAT claim reworded in the scope's day-kinds paragraph; MEH.HBO8 added to days.csv day 38 note.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS (after fixes). 5 FIRM, 4 SOFT. The five fixed FIRMs: unit 9's teamwork record moved to the check day, per the frame; unit 16's first self-check added; the unit 14 food-free station added; the sensitive units' practiced codes marked `~`, per the progression; the HECAT claim corrected and MEH.HBO8 added for unit 10. Files changed: docs/courses/health-grades-9-to-12/scope-and-sequence.md, data/plans/health-grades-9-to-12/days.csv. sequence.py check: 0 failures. Gate: 0 new failing lines.

<!-- read-hashes {"ss:health-grades-9-to-12": {"docs/courses/health-grades-9-to-12/scope-and-sequence.md": "18d762bb80c98144", "data/plans/health-grades-9-to-12/days.csv": "b4acfe40ea3fbae6"}} -->
