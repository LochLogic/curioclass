STATUS: PASS
Line: ss computer-science-grade-10 (trusted final read)

Read cold: docs/courses/computer-science-grade-10/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-10/days.csv (the scope columns; the file holds only those 11 columns), against the frame (in full), the course's rows in frames.csv and course-list.csv, the 15 grade 10 rows of data/progressions/computer-science.csv, the lens, STANDARD.md, APPROACH.md, the edges file and AGENTS.md's two read bullets. The scope carries the frame closely: unit spans, checks, readiness days, seams, device days, the Candidate cells, the safety lines and every owned id's teaching and assessment all agree. The read found 2 FIRM: the scope claims disability-content guards on days 42 to 47 but day 46 in days.csv had none, and the shorter path says no fold-in removes a modify day when spare-list day 16 is a modify lesson. Both are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 46 (scope-and-sequence.md Unit 5, "disability content on days 42 to 47 and 51") | FIRM | scope and days.csv contradict; sensitivity control | Unit 5's prose places the frame's disability guard on days 42 to 47. Day 46 (prototype from the persona-card needs) is the only day in that span whose note did not have it | Appended to day 46's note the same line days 42 to 45 and 47 carry: "Disability content: persona cards in the wording the sensitivity read settles; read aloud, never acted; no student is asked about their own abilities or singled out for an assistive tool." |
| scope-and-sequence.md:140-142 (Shorter path) | FIRM | false claim, contradicts days.csv | "no fold-in removes a modify day", but spare-list day 16 is a Fluency modify lesson (days.csv; frame unit 2 lesson 5) that folds into day 15 | Reworded: no *marked* fold-in removes a modify day (the spare list's day 16, the clarity modify, folds into day 15, the unit's other modify lesson), and no fold-in removes the only practice of a scored performance |
| days.csv day 1 note | SOFT | precision | Says grade 7 day 1 opens on a guessing game; grade 7 day 1 is a "twenty-line quiz program" (grade 8 day 13 is a word-guess game, right) | Leave; or "grade 7 day 1 opens on a quiz and grade 8 day 13 on a guessing game" |
| scope-and-sequence.md:5-7 (Calendar formula) | SOFT | precision | "no stagger rule binds it (CALENDAR.md rules 1 and 3 cover K to 8)": rule 4 covers 9 to 12 (week 32 the finals week), which the frame cites | Could add "rule 4 only sets week 32 as the finals week" |
| scope-and-sequence.md Shorter path, 40-minute line | SOFT | precision | "a check lesson holds its one scored performance of about 25 minutes": day 19 holds about 25 plus 10 minutes (the frame's own split), which still fits in 40 minutes | Accepted |
| days.csv readiness days (1, 11, 20, 31, 41, 53) | SOFT | wording vs frame | The frame gives grade 9 readiness items to students who did not take grade 9. The scope gives them to every student and reads them as retrieval for the others. This is a superset, and the reason is stated (a teacher cannot always tell who took grade 9) | Accepted |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none. (Small note only: the frame's unit 1 teacher-notes cell still says "The guessing game uses numbers only, no names", left over from before the bus timetable anchor. That is a frame wording matter, not a scope fault.)
For the layers below: s05 and day 46's day plan should carry the persona-card disability guard now in day 46's note.

Checked:
- Units 6, in frame order and names; spans 1-11, 12-20, 21-28, 32-41, 42-53, 54-61 = 11, 9, 8, 10, 12, 8 = 58; checks 29, 30, 62, 63; respond 31, 64; total 64; frames.csv 6 units, 64 days, 45 min, 2 a week, 32 weeks; course-list rows grade:10.
- Days 1..64 with no gaps. school_day matches the formula on all 64 rows (script). Weeks: unit 1 w1-6, unit 2 w6-10, unit 3 w11-14, check w15 (72, 74), respond w16 (77), unit 4 w16-21, unit 5 w21-27, unit 6 w27-31, year-end 154 (w31) and 157, 159 (w32).
- Kinds valid. Fluency on days 4, 7, 15 and 16, as the frame sets. Device days 3-5, 7-10, 14, 33-35, 38, 40, 46, 47 = 15, as the frame (day 15 paper by default). Each carries the four paths, the halfway switch and the two safety lines. Security days 26-29 carry the case-card-only line. Health's steps are on 26-29, 54, 58, 60 and 61. Home internet is on 54 and 55.
- All 15 grade 10 rows are placed. The 12 owned ids are assessed after teaching: RD-17 and PD-13 on day 10; PS-03 and ML-06 on day 19; NT-34, NT-35 and SE-32 on day 29; DC-23 and DC-24 on day 40; IM-09 on day 51; HU-43 on day 61; ET-41 on day 62. The `~` ids (DI-25, CE-46, HI-39) are never counted as met. All 17 codes exist in the CSTA ids and statements files. No Specialty id.
- Seams: every grade 9 and grade 8 pick-up lands on the lesson the frame names, with readiness on days 1, 11, 20, 31, 41 and 53. The packet-strip item is on day 20 and the reviews on days 7 and 22. The Candidate cells are on days 8, 13, 21, 34, 42 and 54.
- Checks match the frame's check table (day 30 carries PD-13 unscored; day 63 carries DC-23 and the unit 5 product).
- Shorter path arithmetic: 4 x 45 = 180 minutes, 60 of 64 days; 10 x 45 = 450 minutes, 54 days.
- Facts: IC3 alert I-041124-PSA (April 11, 2024) exists (search result; the page refused an automated read). Also right: Bauserman v. UIA (Mich. 2022), MiDAS 2013 to 2015, COPPA 1998, OET AI report May 2023, IEA "Energy and AI" 2025, the ADA, Section 508, IDEA, grade 9 day 49 (a network diagram read and a request traced), grade 8 day 13 (a word-guess game) and later.csv L149.
- sequence.py check: 0 failures. frame.py check: "frame computer-science-grade-10: 0 failure(s)".

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. data/plans/computer-science-grade-10/days.csv day 46: the disability-content guard was appended to the note. This was a single-line text edit; no other row was re-quoted, and the file was verified to parse with 11 fields on every row.
2. docs/courses/computer-science-grade-10/scope-and-sequence.md Shorter path: the modify-day claim was narrowed to the marked fold-ins, and spare-list day 16 is named.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. Gate: 0 failing lines for computer-science-grade-10. It also printed "FAIL no baseline for computer-science-grade-10" with 3 uncommitted files (days.csv, frame.md, scope-and-sequence.md), so it could not split new lines from old. That contradicts the brief's stored baseline, and the lead needs to check it. Result after fixes: PASS.

<!-- read-hashes {"ss:computer-science-grade-10": {"docs/courses/computer-science-grade-10/scope-and-sequence.md": "d684c19c6940b22e", "data/plans/computer-science-grade-10/days.csv": "0ff509eafd779c10"}} -->
