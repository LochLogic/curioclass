STATUS: PASS
Line: ss computer-science-grade-7 (trusted final read)

Read cold: docs/courses/computer-science-grade-7/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-7/days.csv (scope columns only), against the green frame (docs/courses/computer-science-grade-7/frame.md), the course's rows in frames.csv and course-list.csv, and the 19 grade 7 rows of data/progressions/computer-science.csv. Units, day spans, checks, respond days, readiness days, school days, device days, owned and used-again ids and safety and sensitivity controls all agree with the frame and the rows. The read found 4 FIRM faults. Two day kinds contradicted the frame's Day kinds bullet. Two Seams retrievals the frame places were not carried. One line misstated the frame's second-lesson length. All are fixed in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 50 | FIRM | contradicts frame | Kind is Understanding, but the frame's Day kinds bullet names unit 5 session 50 (a society day) as Application | kind set to Application |
| days.csv day 58 | FIRM | contradicts frame | Kind is Understanding, but the frame's Day kinds bullet names unit 6 session 58 (society: two views) as Application | kind set to Application |
| days.csv days 34 and 26 | FIRM | seam not carried | The frame's Seams table places the g6-ml-hypothesis retrieval in unit 4 sessions 34 and 36, and g6-data-about-people with g6-precision-metadata in session 26. Day 34 retrieved only g6-model-algorithm, and day 26 only g6-precision-metadata | Day 34: retrieves "g6-model-algorithm; g6-ml-hypothesis", note "retrieval of grade 6 flowcharts and of how a grade 6 classifier decides". Day 26: retrieves "g6-precision-metadata; g6-data-about-people", note "retrieval of grade 6 metadata and data about people" |
| scope-and-sequence.md:85 | FIRM | claim the source does not support | Says the frame fixes each second check lesson at about 30 minutes with ten-minute items. The frame's mid-year second lesson (day 32) is about 25 minutes, with items of 10 and 12 minutes | Now reads "the frame fixes each second lesson's short items (about 25 minutes mid-year, about 30 year-end, about ten minutes per id)" |
| scope-and-sequence.md:19; days.csv days 5 and 7 | SOFT | wording vs frame | The debugging routine is "six steps" here. The frame's unit 1 text calls it a "four-step routine". The moves are the same (compare and find-first are split, change and retest are split), and the six-step form matches grade 8's frame | Accepted; see For the layer above |
| scope-and-sequence.md:83 | SOFT | precision | The list of other grade 7 mid-year check days leaves out the visual arts, theater and media arts days (83) and music (92). The claim itself (no other check on 78 or 80) is true | Accepted |

Counts: 4 FIRM, 2 SOFT.

For the layer above: The frame's unit 1 "What students learn" calls the debugging routine a "four-step routine (predict, run, find the first line where the run differs from the trace, change one thing and rerun)". Grade 8's frame and this scope use the six-step wording (predict, run, compare, find the first place it goes wrong, change one thing, test again). The frame could match the six-step wording at its next edit. This does not block the scope.
For the layers below: Unit plans or day pages that quote day 50 or day 58 as Understanding, or quote days 26 and 34 as opening on one grade 6 row, should follow the new days.csv values.

Checked:
- Units: 6, with names and order as the frame sets. Spans: unit 1 days 1 to 10, unit 2 days 11 to 22, unit 3 days 23 to 30, unit 4 days 34 to 43, unit 5 days 44 to 54, unit 6 days 55 to 61. Teaching days 8, 10, 8, 8, 9 and 7 make 50. Unit days total 58, with 4 check days and 2 respond days, 64 in all. This matches frames.csv (6 units, 64 days, 45 minutes, 2 a week, 32 weeks).
- Teaching days: 64 minus 4 end-of-unit days (9, 21, 42, 53), minus 4 check days, minus 6 respond days (10, 22, 33, 43, 54, 64) leaves 50. List days 11 to 13 are 3 of 50, or 6 percent, under bar C1.
- School days: every row fits the rule that day 2k-1 is school day 5k-2 and day 2k is school day 5k. Checks 31 and 32 fall on school days 78 and 80 (week 16). Respond day 33 is on 83 (week 17). Check day 62 is on 155 (week 31), and days 63 and 64 are on 158 and 160 (week 32). Unit week ranges in the headings are right.
- calendar.csv: no other grade 7 check falls on school day 78 or 80. The days the scope names are right: physical education 76 and 77, SEL 75, health 84, dance 83, ELD 85 and 86, library 89.
- Device days: 2, 5, 7, 12 to 14, 16 to 20, 23, 25, 36 to 38 and 46, which is 17 days, as the frame says. Each one carries the four ways a device day runs, the table and cords line, and the 3-minute and 4-minute device minutes. Day 45 carries the yarn and walkway line.
- Health's "If a student tells you something" steps appear on days 26 to 30 and on days 47, 48 and 52.
- Ownership: all 15 owned ids are taught before they are assessed. The used-again ids (VD-16, PD-15, DC-23, HW-30, HU-43) are always written with ~ and never claimed. All 20 codes exist in csta-2026-ids.txt.
- Readiness checks sit on days 1, 10, 22, 33, 43 and 54, with worked examples on days 2, 11, 23, 34, 44 and 55. Every other Seams retrieval session matches days.csv.
- Grade 8's day 41 readiness check does cover a grade 7 unit 4 that was left out, which supports the scope's line 55.
- Assessment minutes: day 9 is 17 + 18 = 35, and day 21 is 8 + 7 + 20 = 35. Days 31, 32, 62 and 63 carry the frame's minutes. The shorter path saves 4 x 45 = 180 minutes.
- Facts: OPM breach 2015 and the House Oversight report 2016; the FCC vote of 2025-09-30, 2 to 1, ending E-Rate support for hotspot lending and school bus Wi-Fi; NISTIR 8280, December 2019; Koenecke and others, PNAS 2020, about twice the error rate; telephone operators mostly women.
- sequence.py check: 0 failures. frame.py check: 0 failures for this course, with notes on 64 days and 1 Pending marker (base texts).

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv day 50: kind changed from Understanding to Application.
2. days.csv day 58: kind changed from Understanding to Application.
3. days.csv days 26 and 34: the second Seams retrieval was added to the retrieves column and the note.
4. scope-and-sequence.md line 85: the second-lesson minutes now match the frame.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. Gate: 0 failing lines for the course before and after the edits, so 0 new failing lines. There was no stored baseline: the gate reported "no baseline" because frame.md was already uncommitted. Result after fixes: PASS.

<!-- read-hashes {"ss:computer-science-grade-7": {"docs/courses/computer-science-grade-7/scope-and-sequence.md": "321c3ca75068f051", "data/plans/computer-science-grade-7/days.csv": "289b125f9448b1f7"}} -->
