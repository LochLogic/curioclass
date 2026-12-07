STATUS: PASS
Line: ss computer-science-grade-1 (trusted final read)

Read cold: docs/courses/computer-science-grade-1/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-1/days.csv (scope columns only; the file holds no day-layer columns yet), judged against the green frame (frame.md, frames.csv and course-list.csv rows), the 15 grade 1 rows of data/progressions/computer-science.csv, the lens, STANDARD.md, APPROACH.md, the edges file, AGENTS.md read rules and the CSTA id and statement lists. The scope matches the frame on units, day spans, kinds, device days, safety lines, seams, course-level checks and the calendar, and every owned row is taught before it is assessed. The read found 2 FIRM faults: day 5 had a second spoken item that the frame rules out, and the shorter-period plan claimed the course-level checks fit a 25-minute period when they do not. Both are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:66-71, :227-229 (For the lead 2); days.csv day 5 goal and note | FIRM | contradicts frame | The frame's unit 1 cell makes E1-SYS-SE-12 "the one spoken item" on day 5, with E1-SYS-HW-11 "met on paper". The scope and day 5 also added a spoken E1-SYS-HW-11 prompt (two prompts, 35 s a child, 4 min a group). For the lead 2 also said wrongly that "the frame's day 5 lists three spoken prompts". | Day 5 spoken = E1-SYS-SE-12 only, about 20 s a child and 3 min a group; E1-SYS-HW-11 is stated as met on paper (match read aloud). Unit 1 Assessments now say "one spoken prompt". For the lead 2 is rewritten to match the frame. |
| scope-and-sequence.md:208-210 (Shorter path, shorter period) | FIRM | cannot run in its minutes | In a 25-minute period, days 13 and 27 need 3 settle + 5 read-aloud + about 15 for five groups + 4 collect = 27 minutes. The scope claimed they "keep the 15-minute paper task with the spoken groups heard during it". | Added: on days 13 and 27, four groups are heard in the sitting and the fifth during the respond day's three-minute retrieval opening, on a new item of the same kind, before any reteaching (3+5+12+4 = 24). |
| scope-and-sequence.md:48 (spaced retrieval sentence) | SOFT | precision | "chosen to space the rows the next course-level check samples" does not fit days 14 and 28 (g1-hardware-parts, not sampled) or day 22 (g1-patterns-ai, not sampled at year-end). | Leave as is, or say "mostly". |
| days.csv day 31 note | SOFT | precision | It allows the E1-SOC-HI-14 difference to be "also said aloud" in the group turn. The frame keeps CE-16 as the one spoken item. This is optional and adds only seconds. | Accept. |
| days.csv day 3 codes | SOFT | order | E1-SYS-SE-12 is tagged on day 3 (the teacher signs out), and k-public-private is retrieved only on day 4. This matches the progression note, which says children watch the sign-out, so it is minor. | Accept. |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: none. No unit plans or day-layer columns exist yet for this course.

Checked:
- Totals: units of 6, 6, 8, 4 and 4 days = 28, plus check and respond days 13, 14, 27 and 28 = 32 days. That matches frames.csv (5 units, 32 days, 30 minutes, 1 a week, 32 weeks). Teaching sessions are 4, 6, 6, 4 and 2 = 22.
- school_day = 5n for all 32 rows, so week = n. Days are numbered 1 to 32 with no gaps. Stretch and unit values are 1 to 5 plus C. Kinds and assess values are valid.
- Kinds against the frame: Fluency on days 9 and 19, Application on days 10, 20 and 24. Device days are 3, 16, 17, 19 and 20, with the paper path until L148 (checked in later.csv; L149 checked too).
- Safety lines: device and floor-grid lines are on days 3 and 16 to 20, with the wheelchair alternative. The privacy and sensitivity lines from the frame are on days 1, 2, 4, 11, 12, 15, 23, 25, 26, 29 and 30. Health's "If a student tells you something" steps are named on day 4.
- All 15 grade 1 rows are taught and assessed after they are taught. E1-ALG-IM-03 is observed on days 11 and 12 after days 8 and 9. E1-SYS-IM-13 is observed on days 3 and 4 after day 1.
- Each kindergarten assumes row is retrieved in its row's first session. g1-split-task comes before g1-code-sequence.
- All 16 E1 codes exist and are used as their statements read. No Specialty id and no `~` code is used.
- The course-level check codes and minute plans match the frame. The 30-minute plans add up: 3 + 5 + 18 + 4. Five groups take about 15 minutes at 20 to 25 s a child.
- Core check weeks and the "specials do not count" rule were checked against CALENDAR.md rule 1. The Sources-not-loaded day list matches the frame's Source map.
- The shorter-year fold-ins of days 9 and 19 give 30 days, with nothing assessed on the folded days.
- sequence.py check: 0 failures. frame.py check: 0 failures for the course (one Pending note only).

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. Day 5 now has one spoken item, as the frame sets. Changed: scope Unit 1 Assessments (lines 66-71), For the lead 2, and days.csv day 5 goal and note (edited with the csv module; round-trip byte-identical otherwise).
2. The shorter-period line now hears the fifth spoken group of days 13 and 27 in the respond day's retrieval opening (scope Shorter path).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. gate: 0 failing lines for computer-science-grade-1 now. Note: the gate reported no stored baseline. Before any edit of mine, days.csv and frame.md were already uncommitted, so it cannot compare new lines with old. Its full count of failing lines for the course is 0, so there are no new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:computer-science-grade-1": {"docs/courses/computer-science-grade-1/scope-and-sequence.md": "cd2dace9e2a7983d", "data/plans/computer-science-grade-1/days.csv": "949bdc651044433f"}} -->
