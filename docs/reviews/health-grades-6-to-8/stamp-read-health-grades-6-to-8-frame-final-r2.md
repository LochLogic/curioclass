STATUS: PASS
Line: frame health-grades-6-to-8 (trusted final read)

Read docs/courses/health-grades-6-to-8/frame.md in full, cold, against its frames.csv and course-list rows, all 63 owned rows of data/progressions/health.csv (grades 6, 7, 8), the grade 4 and 5 rows that hand on to it and the grade 9 rows that pick it up (one hop), and the health context files. Counts, days, weeks, placements, seams, models, HECAT tags and costs all hold. As found, the read FAILED on four FIRMs: the three grade 8 sensitive units (28, 29, 30) named practiced indicators and leave-out owners that contradict their progression rows (frame.py also flagged them), the sensitive-indicator coverage list in "Sensitive units and the leave-out rule" named indicators no sensitive row touches and missed one that does, and "Readiness and retrieval" said every row grade 7 assumes is a grade 6 row, which contradicts the two grade 5 handoffs in the same frame and in the rows. All four are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:103 | FIRM | contradicts self and rows | "every row grade 7 assumes is a grade 6 row of this course", but g7-fn-judge-claims assumes g5-fn-claims-that-hurt and g7-s-online-boundaries assumes g5-s-online-safety (lines 108-110, 220-222) | add ", except two grade 5 rows (below)" |
| frame.md:116-117 | FIRM | false claim vs rows | coverage list for sensitive rows names S4.8.7, S4.8.8, S4.8.9 (no sensitive row touches them) and omits S3.8.3 (g8-sh-prevention-and-health) | list: S3.8.1 unit 2, S4.8.1 unit 3, S1.8.2 unit 1, S3.8.3 unit 13, S4.8.3 unit 11, S4.8.4 unit 14, S4.8.10 unit 24 |
| frame.md:361 (unit 28) | FIRM | contradicts row | says practices S4.8.8 and S4.8.9 (unit 24), leave-out "unit 24"; row g8-v-dating-and-assault is ~S4.8.4; ~S4.8.3, still met in g7-s-online-boundaries and g7-meh-seek-and-give-support | practices S4.8.4 (unit 14) and S4.8.3 (unit 11); leave-out "units 14 and 11" |
| frame.md:362 (unit 29) | FIRM | contradicts row | says practices S4.8.10 and S4.8.7 (unit 26), leave-out "units 24 and 26"; row g8-meh-suicide-help is ~S4.8.10; ~S4.8.3, still met in g8-meh-express-concern and g7-meh-seek-and-give-support | S4.8.3 (unit 11) for S4.8.7; leave-out "units 24 and 11" |
| frame.md:363 (unit 30) | FIRM | contradicts row | says practices S4.8.8 and S4.8.9 (unit 24), leave-out "unit 24"; row g8-sh-prevention-and-health is ~S3.8.3; ~S4.8.3, still met in g7-phw-credible-sources and g7-meh-seek-and-give-support | practices S3.8.3 (unit 13) and S4.8.3 (unit 11); leave-out "units 13 and 11" |
| frame.md:64-65 | SOFT | fact precision | states a 2025 youth tobacco survey figure (2.6 percent middle school current e-cigarette use) though line 68 says figures are entered at the expert read, never from memory; not confirmed in this read | expert read confirms or replaces the figure with its source and year |
| frame.md:10-12 | SOFT | layer data | frames.csv per_week 2 is a round-up of "one or two, three every two weeks" (1.5 average; 144 / 96); harmless but not exact | none needed in the frame |
| frame.md:345 (unit 12) | SOFT | runnability | day 6 holds a full end-of-unit check plus a ten-minute readiness check in 45 minutes; tight | unit plan keeps the check to two scenarios |
| frame.md:359 (unit 26) | SOFT | runnability | day 7 scores team record, monitoring sheet, an unseen log and an unseen team scene in one 45-minute day | unit plan scores the team record outside the sitting |
| frame.md:27-30 | SOFT | wording | the "daily nine-week route" sentence reads as a plan inside a course that has no routes (line 101) | trim or move to For the lead |

Counts: 5 FIRM, 5 SOFT. (The three sensitive units count as three FIRMs; with the two summary lines that makes 5.)

For the layer above: none
For the layers below:
- Units 28, 29, 30 unit plans and the scope and sequence should carry the corrected practiced indicators and leave-out units (14 and 11; 24 and 11; 13 and 11).

Checked:
- frames.csv: 30 units, 144 days, 45 minutes, 96 weeks (3 x 32), year; course-list rows file:health&grade:6|7|8.
- Unit days: grade 6 5+4+6+5+4+5+5+5+2+3 = 44; grade 7 5+6+6+3+4+6+4+4+2+2+2 = 44; grade 8 5+7+6+6+7+6+2+2+3 = 44; plus 4 course-level days a year = 48; 144 total. Each unit's day list matches its count.
- Mid-year check on course day 25 (units before it total 24 in each year), year-end on day 47 (24 + 2 + 20); with a one-then-two week pattern, day 25 is week 17 and day 47 is week 32; every unit week range in Cross-subject matches (for example unit 26 days 27 to 33 = weeks 18 to 22, five weeks).
- All 63 owned rows placed exactly once (21 a grade); owned codes 13 / 17 / 16 = 46, matching the 46 NHES.S*.8.* indicators in nhes-2024.txt; every ~ code is shown as practice only.
- Every assumes and hands_on pair with grades 4, 5 and 9 answers at both ends (script); seam tables match the rows; no intra-grade assumes order issue; grade 8 readiness checks for g5-phw-surroundings-community and g6-phw-adult-or-professional on course day 97.
- HECAT HBO tags per unit equal the union of the rows' tags (all 30 units).
- Models carried: every unit and row cited carries that model in model_in.
- STANDARD.md section 4 two-topic claims for standards 2 to 8 hold with sensitive rows removed; each year touches all eight standards.
- Costs: 30, 31 (46 with helmet), 27 + 12 = 39; all within the $40 ceiling.
- NHES 2007 80 hours, grades 3 to 12, page 76, matches APPROACH.md; back seat until 13 (NHTSA) matches the row; safe-messaging, disclosure and leave-out controls match the row notes.
- python -X utf8 scripts/frame.py check: 0 failures; the unit 28-30 notes it raised are gone after the fix.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 103: now "every row grade 7 assumes is a grade 6 row of this course, except two grade 5 rows (below); grade 8 ...".
2. Line 117: now "(... S3.8.1 in unit 2, S4.8.1 in unit 3, S1.8.2 in unit 1, S3.8.3 in unit 13, S4.8.3 in unit 11, S4.8.4 in unit 14, S4.8.10 in unit 24)".
3. Unit 28: "Practices NHES.S4.8.4 (owned in unit 14) and NHES.S4.8.3 (owned in unit 11); owns no indicator. ... Leave-out note: the course still meets these skills in units 14 and 11."
4. Unit 29: "Practices NHES.S4.8.10 (owned in unit 24) and NHES.S4.8.3 (owned in unit 11); owns no indicator. ... Leave-out note: the course still meets these skills in units 24 and 11."
5. Unit 30: "Practices NHES.S3.8.3 (owned in unit 13) and NHES.S4.8.3 (owned in unit 11); owns no indicator. ... Leave-out note: the course still meets these skills in units 13 and 11; the school or family decides."
`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS: PASS. 5 FIRM found, 5 fixed (grade 8 sensitive units 28 to 30 practiced indicators and leave-out owners now match their rows; sensitive coverage list corrected; grade 7 readiness line now names the two grade 5 rows). 5 SOFT, the main one being that the 2025 youth tobacco figure in the brief needs the expert read to confirm it. For the layer above: none.


## Lead addendum (cross-course fact, after the scope read)
The scope read found the PE table giving PE unit 11 as grade 7 weeks 13 to 16 and unit 14 as weeks 27 to 31; the PE 6 to 8 frame (green) gives weeks 12 to 15 and 26 to 31. Lines 421 to 423 now match the PE frame; the order (health first) is unchanged. No other line changed. frame.py check: 0 failures. Still PASS.

<!-- read-hashes {"frame:health-grades-6-to-8": {"docs/courses/health-grades-6-to-8/frame.md": "72795b57e86c41da"}} -->
