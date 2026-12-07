STATUS: PASS
Line: ss computer-science-grade-12 (trusted final read)

Read cold: docs/courses/computer-science-grade-12/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-12/days.csv (scope columns; the file has no shows or check_min columns), against frame.md, the course's frames.csv and course-list.csv rows, the 11 grade 12 rows of data/progressions/computer-science.csv, the lens, STANDARD.md, APPROACH.md, the edges file and AGENTS.md's two bullets. The scope agrees with the frame on units, spans, checks, respond and readiness days, device days, S1 time and safety lines, and every owned row and code is taught before it is assessed. Two FIRM faults were found and both are fixed: the frame's unit 5 day 4 retrieval of g11-career-plan was missing from day 60, and the standards table said S1-SWD-PP-08's version control part was "met" on day 55 when the frame says it stays part met. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 60 (and scope-and-sequence.md:51) | FIRM | contradicts frame | Frame Seams places the g11-career-plan retrieval on unit 5 days 2 and 4 (course days 58 and 60); day 60 opened on "one skill named with its evidence from unit 3 or 4" and retrieved g12-refine-with-users, and the scope table listed days 58, 59, 61 | Day 60 note opening now reads "the skill the student's grade 11 role needed, or for a student without grade 11 a unit 3 role's skill, named with its evidence from unit 3 or 4 (g11-career-plan)", and retrieves = g11-career-plan; scope line 51 now reads "Retrieval days 58, 59, 60, 61" |
| scope-and-sequence.md:201 | FIRM | false claim / contradicts frame | "45; 55 (version control part met)" says the version control part is met, but the frame (Devices) and day 31/45 keep it part met for every class until the editor's offline version history exists | Now "45; 55 (review part sampled; the version control part stays part met)" |
| days.csv days 9, 29, 31, 50, 53, 59, 61 | SOFT | retrieves label | The `retrieves` value does not always name the row the opening task actually retrieves (for example, day 31 opens on day 30's review step but lists g11-evaluate-vs-spec, and day 59 opens on day 58's chart but lists g11-career-plan). This is a recurring pattern. | Accepted; the unit plans can align them |
| scope-and-sequence.md:233-246 | SOFT | quantity precision | Fold-in days 37 and 38 are device days (about 33 teaching minutes), but the table counts 37 each, so the spare-list total is about 291, not 299. Day 6 also counts a full 37 minutes although some of its work moves into days 5 and 7. | Accepted; does not change any day count or the C1 bar |
| scope-and-sequence.md:212-214 | SOFT | precision | Days 29 and 30 are paper days (about 38 teaching minutes), but the S1 arithmetic uses "5 of 37" | Accepted; the percentage is unchanged at 9.2 |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none. (Note for the lead, not a fault in the frame: the frame's C1 paragraph opens with "4.5 day-equivalents" and then gives "about 4.77"; the 4.77 is the figure the scope uses.)
For the layers below: the unit plan for unit 5 should keep the day 60 opening on g11-career-plan; the unit plans may align `retrieves` labels with their openings (days 9, 29, 31, 50, 53, 59, 61).

Checked:
- 64 rows, days 1 to 64 with no gaps. The units run 11/11/21/7/8 days, the checks fall on days 23, 24, 54 and 55, and the respond days are 11, 25, 46, 56 and 64. That gives 52 teaching days (64 - 3 end-of-unit - 4 check - 5 respond). This matches frames.csv (5 units, 64 days, 45 min, 2 a week, 32 weeks) and course-list (rows grade:12).
- school_day: every row matches 5k-3 / 5k-1. The week claims hold: unit 1 is weeks 1-6, unit 2 weeks 6-11, the checks fall in week 12, respond day 25 in week 13, unit 3 weeks 13-23, unit 4 weeks 24-27, day 54 week 27, days 55-56 week 28, unit 5 weeks 29-32, day 7 week 4, day 14 week 7, day 10 week 5 and day 63 week 32.
- Frame day mapping: S1 first day is 29, the first user round is 50 and CE-46's first day is 60, all Understanding. The modify days are 6 and 32. The device days are 4, 32-43, 48 and 50-53, which is 18. Readiness falls on days 1, 11, 22 (grade 9), 25, 46 and 56. Day 28 acts on the day 22 results. The other frame retrieval seams also hold: 2, 4, 7, 13, 15, 18, 27, 29, 47, 49 and 58.
- S1 time: 0.5 + 1 + 0.5 + 0.5 + 1 + 1 + 2 x 5/37 = 4.77 of 52, which is 9.2 percent. With the spare list it is 3.87 of 42 (9.2 percent). On the four-day path it is 4.37 of 48 (9.1 percent). Fold-in minutes: 4 x 29 = 116.
- Sitting minutes: day 10 is 12 + 10 + 13 = 35, day 23 is 8 + 12 + 15 = 35, day 45 is 12 + 10 + 13 = 35, day 54 is 10 + 12 + 13 = 35 and day 55 is 3 x 10.
- Ladder: all 14 codes exist (10 in csta-2026-ids, 4 in specialty-ids), and each is assessed only after its teaching days. The ~HS-PRO-PD-12 and ~HS-ALG-PS-01 capstone rows are not claimed. All 10 owned rows plus the capstone row are placed.
- Safety and controls: no live generated-text tool, no accounts, the four ways, the open/save minutes and the cords/two-hands lines on every device day, the driver/navigator switch with a stretch break on build days, health's steps on the data-policy and unit 5 days, the invented bus route, no personal data in projects, and the unit 5 leave-out for students 18 and over.
- Facts: ADA Title II web rule April 2024; Copyright Office Part 2, January 2025; Thaler v. Perlmutter, D.C. Cir., March 2025; Section 1201 rule October 2024; Hopper NMAH oral history July 1968; NASA Langley "She Was a Computer When Computers Wore Skirts" 2008; COPPA met in grade 10 (grade 10 frame and g10-history-policy).
- sequence.py check: 0 failures. frame.py check: computer-science-grade-12 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 60: note opening and retrieves changed to g11-career-plan (one row changed, csv module, round-trip identical otherwise); scope-and-sequence.md line 51 retrieval days now 58, 59, 60, 61.
2. scope-and-sequence.md line 201: S1-SWD-PP-08 day 55 cell now says the review part is sampled and the version control part stays part met.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 failing lines for computer-science-grade-12 (so 0 new), but gate.py also printed "FAIL no baseline for computer-science-grade-12" (no build/gates/base-computer-science-grade-12 exists, contrary to the brief), so it could not diff against a baseline. Result after fixes: PASS.

<!-- read-hashes {"ss:computer-science-grade-12": {"docs/courses/computer-science-grade-12/scope-and-sequence.md": "18adf435e33c6e0f", "data/plans/computer-science-grade-12/days.csv": "1e87e86176d71890"}} -->
