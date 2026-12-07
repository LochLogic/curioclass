STATUS: PASS
Line: ss computer-science-grade-6 (trusted final read)

I read docs/courses/computer-science-grade-6/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-6/days.csv on the scope columns. I judged them against the green frame (frame.md, the frames.csv and course-list.csv rows, pin 38:89), the 18 grade 6 rows in data/progressions/computer-science.csv, the edges file, the lens, STANDARD.md, APPROACH.md and the CSTA id and statement files. The scope agrees with the frame on units, order, names, day spans (15, 11, 10, 7, 7, 8), check and respond days, minutes, sessions and school days. Every owned row is placed and assessed, the two `~` begun codes are never scored, and every code exists. The read found 3 FIRM faults: the day 37 check could not run in its minutes, two days were missing the math bridge, and one day's kind contradicted the frame's list. All three are fixed in the scope's home, so the result is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 37; scope-and-sequence.md:186-187 | FIRM | cannot run in its minutes; contradicts frame | Lesson one of the mid-year check ran "about 40 minutes: about 6, 6, 16 and 12" on a device day that also keeps 3 minutes to open and 4 to shut down (47 minutes in a 45-minute session). The frame's Course-level checks table sets about 34 minutes (5, 5, 14, 10) inside the device set-up and shut-down. | Day 37 note: "About 34 minutes inside the device set-up and shut-down: about 5, 5, 14 and 10 minutes"; scope: "about 5, 5, 14 and 10 minutes, about 34 in all inside the device set-up and shut-down". |
| scope-and-sequence.md:205-206 (Shorter path, 40-minute period) | FIRM (follows from the row above) | cannot run in its minutes | "Check days keep their 40 minutes" cannot hold for device check day 37 in a 40-minute period. | Paper checks keep 40 minutes; day 37 trims its device items to about 33 minutes inside the set-up and shut-down (3 + 33 + 4 = 40). |
| days.csv days 6 and 18 vs scope-and-sequence.md:75 | FIRM | scope and days.csv contradict; frame's cross-subject bridge not carried | The scope says days 1 to 6 and 16 to 19 carry the math bridge, and the frame places it on unit 1 sessions 1 to 6 and unit 2 sessions 1 to 4. The notes for days 6 and 18 did not carry it. | Day 6 note adds "Math bridge as day 1."; day 18 note adds "Math bridge as day 16." |
| days.csv day 21; scope-and-sequence.md:26-28 | FIRM | contradicts frame | The frame's Day kinds list names unit 2's Application sessions as 4, 7 and 9 only (16 Application days in the year). Session 6, day 21, runs given programs on chosen inputs and makes nothing, but was marked Application (17). | Day 21 kind changed to Understanding; the scope's Kinds line is now 31 Understanding and 16 Application, and its trace-modify-make bullet names days 21 and 49 as Understanding because they make nothing. |
| days.csv day 37 | SOFT | precision | The note said "School day 87, week 18 (pinned)", but day 38 is the pinned day. | Changed to "(day 38 pinned)", in the line already being edited. |
| days.csv day 27 | SOFT | wording | The goal says the once-a-day log's "day's high it reports is wrong" and leaves out the frame's reference-reading and hourly-against-minute comparison (the frame and the row carry both). | Accepted; the unit plan carries the detail. |
| days.csv day 37 | SOFT | completeness | The DC-22 item leaves out the frame's "say what it added". | Accepted. |
| days.csv day 31 | SOFT | lean | The frame's summaries bridge spans sessions 5 to 7, but day 31 (sort and filter only, no summaries) has no bridge line. | Accepted; the bridge is about summaries, which start on day 32. |
| scope-and-sequence.md:18 | SOFT | precision | "Three-minute retrieval trace or a predict task" leaves out the frame's three-to-ten-minute range for a predict task. | Accepted. |

Counts: 3 FIRM, 5 SOFT. (The shorter-path row is counted with the day 37 FIRM it follows from.)

For the layer above: none.
For the layers below: Unit plans s01 to s06 are not opened. The unit 2 plan should treat session 6 (day 21) as an Understanding run-and-check session, and the mid-year check's lesson one timing is now 34 minutes (5, 5, 14, 10), as the frame sets.

Checked:
- days.csv: days 1..64 with no gaps; stretches 1 to 6 span 1-15, 16-26, 27-36, 40-46, 47-53, 54-61, and C covers 37-39 and 62-64; units 1.1 to 6.1; kinds are valid (after the fix: 31 Understanding, 3 Fluency, 16 Application, 8 Check, 6 Respond; 50 teaching days).
- school_day on all 64 rows equals ceil(n x 89/38) for n up to 38 and 89 + ceil((n - 38) x 71/26) after that. Checks fall on 87 and 89 (week 18), respond day 39 on 92 (week 19), year-end checks on 155 and 158 (weeks 31 and 32), respond day 64 on 160. Unit weeks match the frame: 1-8, 8-13, 13-17, 19-23, 23-26, 27-31.
- All 18 grade 6 owned or begun rows are placed, and each owned code is scored on an end day or a course day after it is taught. ~MS-DAT-IM-28 (day 30) and ~MS-SYS-SE-32 (day 50) are never scored. All 19 codes exist in csta-2026-ids.txt, none are specialty ids, and the statements fit the goals. MS-PRO-PD-15 is the only owned code not sampled on a check day, as the scope says.
- The retrieval table and the `retrieves` column agree with the frame's Picked up table and with the edges file.
- Device days match the frame's list. Every device day carries its paper path, the 3-minute open and 4-minute shut-down, and cords behind the table. The part-met-without-a-device marks are on DC-23, the viewing part of DC-22, ML-06 and the PD-15 shared-tool part. The packet game's walking safety lines are on days 47 and 48. Health's steps are on days 30, 60 and 61. No student data, accounts, home devices or family questions; companies are never named.
- Facts: the Dorothy Vaughan points match the frame's opened NASA biography (West Area Computing from 1949, first African-American manager, programmer). The SSA punched-card records (1930s) and the move to electronic computers (1950s) match the frame, whose ssa.gov page is still Pending. Math unit 6 (weeks 20-24), math unit 8 (weeks 29-32) and science unit 5 (from school day 116) leans match the frame.
- Shorter path arithmetic: 4 x about 35 = 140 minutes; 10 x 35 = 350 minutes, leaving 54 days.
- sequence.py check: 0 failures. frame.py check: computer-science-grade-6 has 0 failures (note: 3 Pending markers, all the frame's).

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. days.csv day 37 note and scope-and-sequence.md Course-level checks: lesson one is about 34 minutes (5, 5, 14, 10) inside the device set-up and shut-down, and the Shorter path's 40-minute line now fits it.
2. days.csv days 6 and 18 notes: the math bridge was added, so the scope's "days 1 to 6 and 16 to 19" holds.
3. days.csv day 21 kind is now Understanding; the scope's Kinds count (31 and 16) and its trace-modify-make bullet are updated.
SOFT fixes applied: day 37 "(day 38 pinned)". Other SOFTs accepted. sequence.py check: 0 failures. Gate: 0 failing lines for the course. The gate could not compare against a baseline: none exists for this course, though the brief said one did, and frame.md, scope-and-sequence.md and days.csv are uncommitted. With 0 failing lines in all, there are 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS, 3 FIRM (all fixed), 5 SOFT. The day 37 check is now 34 minutes as the frame sets (it was 47 in a 45-minute session), the math bridge was added to days 6 and 18, and day 21 is now Understanding to match the frame's kind list. Files changed: /home/user/curioclass/docs/courses/computer-science-grade-6/scope-and-sequence.md and /home/user/curioclass/data/plans/computer-science-grade-6/days.csv. sequence.py check: 0 failures; frame.py check: 0 failures for this course. Gate: 0 failing lines for the course, but no stored baseline exists (the gate printed "FAIL no baseline", exit 2), so I could not compare new against old; please take a baseline after you commit.

<!-- read-hashes {"ss:computer-science-grade-6": {"docs/courses/computer-science-grade-6/scope-and-sequence.md": "751f83605484b244", "data/plans/computer-science-grade-6/days.csv": "4b642166803200b3"}} -->
