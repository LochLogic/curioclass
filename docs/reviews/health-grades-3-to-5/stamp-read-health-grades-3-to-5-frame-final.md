STATUS: PASS
Line: frame health-grades-3-to-5 (trusted final read)

Read docs/courses/health-grades-3-to-5/frame.md in full against its frames.csv and course-list.csv rows, all 60 grade 3 to 5 rows of data/progressions/health.csv (with one hop to the grade 2, 6, 7 and 8 rows named in assumes and hands_on), the health lens, STANDARD.md, APPROACH.md, health-edges.md, AGENTS.md, nhes-2024.txt and data/plans/calendar.csv. As found, the frame agreed with frames.csv (21 units, 90 days, 30 minutes, once a week, year). Every owned row was placed once, and the 39 owned NHES 3-5 codes matched the rows (11, 14 and 14 by grade). It still failed the read on 9 FIRM faults. Its seams did not match the progression after the 2026-12-03 changes to g3-sh-respect-all-people and g4-sh-body-changes, unit 7 contradicted its row on the removable section, two grade 7 handoffs that the frame says are "below" were missing, unit 20 claimed an indicator that its row does not touch, two units heard the spoken step on days the frame's own rule rules out, and the frame contradicted itself on grade 5's one-lesson-a-week calendar and on which grade 3 unit comes last. All 9 are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:168-170, 191 | FIRM | ladder gap / contradicts layer above | The seam says g3-sh-respect-all-people picks up g2-sh-bodies-grow-respect as a "bridge", but the row assumes g2-meh-people-are-different. g2-sh-bodies-grow-respect hands on to g4-sh-body-changes (grade 4), which is not listed. The intro says "units 12 to 15", but unit 16 is also picked up. | Intro now says "units 12 to 16" and that "One grade 2 row skips grade 3: g2-sh-bodies-grow-respect (K to 2 unit 17) is picked up by g4-sh-body-changes in unit 14, sensitive to sensitive only". The table row is replaced with the pair g2-meh-people-are-different to g3-sh-respect-all-people (unit 7) and the pair g2-sh-bodies-grow-respect to g4-sh-body-changes (unit 14) |
| frame.md:88-90 | FIRM | contradicts layer above | "every row grade 4 assumes is a grade 3 row" is false, because g4-sh-body-changes also assumes a grade 2 row | Adds "(except g4-sh-body-changes, which also assumes grade 2's g2-sh-bodies-grow-respect, Seams)" |
| frame.md:313 (unit 14) | FIRM | ladder gap | No retrieval of the assumed g2-sh-bodies-grow-respect | Day 1 "opening with retrieval of g2-sh-bodies-grow-respect (K to 2 unit 17; if it was left out, the one idea it needs is stated)" |
| frame.md:8, 94-97, 306 (unit 7) | FIRM | contradicts row | The frame calls unit 7 an ordinary unit with "no leave-out note and no longer family note". Row g3-sh-respect-all-people (owner decision 2026-12-03) makes it a core unit whose section on gender and who a person likes is removable, with a leave-out note and family note before it and the disclosure steps | The brief bullet and unit 7's notes now state the core unit and its removable section, with the notes before it and disclosure steps as in unit 6. The day 2 check never samples that section |
| frame.md:243 vs 247-271 | FIRM | ladder gap / self-contradiction | The text says g5-fn-claims-that-hurt and g5-s-online-safety hand on to grade 7 "(Handed on, below)", but the table did not list them | Added rows: g5-fn-claims-that-hurt, unit 16, to g7-fn-judge-claims; g5-s-online-safety, unit 17, to g7-s-online-boundaries |
| frame.md:319 (unit 20) | FIRM | claim the row does not support | "Practices ... NHES.S4.5.6 (owned in unit 18)": g5-v-body-safety carries ~S4.5.4 and ~S3.5.1, not S4.5.6 (frame.py also flagged S3.5.1 as unnamed) | "Practices NHES.S4.5.4 (owned in grade 4 unit 12) and NHES.S3.5.1 (owned in grade 3 unit 3)" |
| frame.md:74-75 vs 311 (unit 12), 317 (unit 18) | FIRM | self-contradiction | The rule says the spoken step is heard from a third of the class on the second-to-last day and from the rest on the check day. Unit 12 heard the first third on day 3 of 5. Unit 18 heard half on day 1 and the rest on day 2, with none on the check day | Unit 12: the third moves to day 4. Unit 18: half on day 2 and "the conflict steps heard from the rest" on day 3 |
| frame.md:12-13 | FIRM | self-contradiction (counts) | "One lesson a week ... 30 weeks a year", but grade 5's week-14 pin puts unit 17's 5 days in weeks 10 to 13 (calendar.csv and the frame's own SEL table) and leaves week 15 empty | Adds "in grade 5 the week-14 pin below puts unit 17's five days in weeks 10 to 13, so one of those weeks holds two lessons and week 15 holds none" |
| frame.md:101, 304 (unit 5) | FIRM | self-contradiction | "sensitive units sit after its non-sensitive units (in grade 3, unit 7 follows unit 6)" and unit 5 "Last non-sensitive unit of grade 3", while non-sensitive unit 7 is last | "Each year's sensitive units sit at the end of its year, before the year-end check (in grade 3, core unit 7 alone follows unit 6)"; unit 5 "Last grade 3 unit before sensitive unit 6 and core unit 7" |
| frame.md:214 | SOFT | wording | "Ordinary to sensitive" for unit 7 | Changed to "Core to sensitive" (fixed while editing) |
| frame.md:315 (unit 15) | SOFT | cross-subject order | Day 2 (week 2) says water is "named from PE grade 5's food and drink row", but PE unit 20 runs weeks 15 to 17, after it | "water before and after activity named (PE unit 20 teaches it later)" |
| frame.md:305 (unit 6) | SOFT | completeness | The at-home disclosure line names only the child abuse hotline; APPROACH.md also names the 988 line by purpose | Add "and the 988 crisis line" |
| frame.md:58-61, 302/311/316 | SOFT | sources | Rows g3-t-tobacco-facts, g4-t-saying-no and g5-aod-refuse-alcohol-drugs ask that a named survey source state it describes older students | Add "the source named as describing older students" to the norm bullet |
| frame.md:313 (unit 14) | SOFT | leave-out | If unit 14 is left out, its days extend unit 11, but its skills are those of units 10 and 12 | Consider extending unit 12 |
| frame.md:280 (Models) | SOFT | precision | goal-plan lists g4-pa-warm-up as a user, but that row has no model_in | Say "the activity week uses the plan sheet" or drop it |
| frame.md:306 (unit 7) | SOFT | placement | The removable section has no day named | Name it as a closing part of day 1 that can be skipped |

Counts: 9 FIRM, 7 SOFT.

For the layer above:
- data/progressions/health-edges.md, K-2 to 3-5: replace "g2-sh-bodies-grow-respect gives g3-sh-respect-all-people" with "g2-sh-bodies-grow-respect gives g4-sh-body-changes", and add g3-sh-respect-all-people to the g2-meh-people-are-different line. 3-5 to 6-8: add "g5-fn-claims-that-hurt gives g7-fn-judge-claims" and "g5-s-online-safety gives g7-s-online-boundaries". The csv already holds all of these.
- docs/courses/health/STANDARD.md section 5 rule 1 ("Respect for families ... 3 to 5 unit 7 ... a leave-out stays only for body or relationship-history content"; "No sensitive content sits inside a non-sensitive unit") conflicts with row g3-sh-respect-all-people (owner decision 2026-12-03: a removable section on gender and who a person likes inside a core unit). Owner call: restate rule 1 to name the removable-section exception.

For the layers below:
- Scope and sequence and unit plans: the unit 7 removable section with its notes, retrieval of g2-sh-bodies-grow-respect in unit 14, the new spoken-record days in units 12 and 18, the doubled grade 5 week in unit 17, and unit 20's practiced codes (S4.5.4, S3.5.1). Not opened, so not confirmed.

Checked:
- frames.csv: 21 units, 90 days, 30 minutes, 1 a week, year. Unit days are 26 / 26 / 25, plus 4 / 4 / 5 check and respond days, for 30 a year. Every week named in the frame matches calendar.csv, including the grade 5 week-14 pin and respond week 16.
- All 60 owned rows are placed once, at the right grade. The owned codes per unit equal the rows' non-~ codes. 39 codes (11/14/14) all exist in nhes-2024.txt, with no ~ code claimed as owned.
- There are no intra-grade assumes. Every assumes and hands_on pair across grade 2 to 3, 3 to 4, 4 to 5 and 5 to 6/7/8 was checked by script against the seam tables (after the fixes).
- Supply costs per year add up to $18 / $20 / $20. The NHES 2007 figure (80 hours in grades 3 to 12) matches APPROACH.md, and 15 hours = 30 x 30 minutes.
- CDC children's activity guideline wording (60 minutes, mostly aerobic, vigorous, muscle and bone at least three days), 988 call or text, and 911 after an adult.
- The sensitive-unit controls match the rows: leave-out, disclosure, no role play of harm, and pictures only.
- `frame.py check`: 0 failures for this course before and after the fixes.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Seams intro and K to 2 table: "units 12 to 16"; "One grade 2 row skips grade 3: g2-sh-bodies-grow-respect (K to 2 unit 17) is picked up by g4-sh-body-changes in unit 14, sensitive to sensitive only (if K to 2 unit 17 was left out, unit 14 opens with the one idea it needs)"; new rows "g2-meh-people-are-different | 14 | g3-sh-respect-all-people | 7 | ..." and "g2-sh-bodies-grow-respect | 17 | g4-sh-body-changes (grade 4) | 14 | Sensitive to sensitive only, skipping grade 3 (above)".
2. Readiness bullet: "(except g4-sh-body-changes, which also assumes grade 2's g2-sh-bodies-grow-respect, Seams)".
3. Unit 14 day 1: "opening with retrieval of g2-sh-bodies-grow-respect (K to 2 unit 17; if it was left out, the one idea it needs is stated)".
4. Units bullet: "unit 7 is a core unit with one removable section". Sensitive bullet: "Unit 7 (respect for every person) is a core unit, not removable, with no puberty, body or relationship-history content; its one short section on respect whatever a person's gender or who they like is removable, with the leave-out note and family note before it (g3-sh-respect-all-people, owner decision 2026-12-03)". Unit 7 notes: "Core unit, not removable (owner decision 2026-12-03). Its one short section ... is removable: the leave-out note and family note (English and Spanish) come before it as STANDARD.md section 5 says, and the disclosure steps are as in unit 6; the day 2 check never samples that section."
5. Handed on table: "| g5-fn-claims-that-hurt | 16 | g7-fn-judge-claims (grade 7) | ... |" and "| g5-s-online-safety | 17 | g7-s-online-boundaries (grade 7) | ... |".
6. Unit 20: "Practices NHES.S4.5.4 (owned in grade 4 unit 12) and NHES.S3.5.1 (owned in grade 3 unit 3)".
7. Unit 12: "the refusal heard from a third of the class" moved to day 4. Unit 18: "the conflict steps heard from half the class" on day 2 and "the conflict steps heard from the rest" on day 3.
8. Days bullet: "in grade 5 the week-14 pin below puts unit 17's five days in weeks 10 to 13, so one of those weeks holds two lessons and week 15 holds none".
9. Sensitive bullet: "Each year's sensitive units sit at the end of its year, before the year-end check (in grade 3, core unit 7 alone follows unit 6)". Unit 5 Why: "Last grade 3 unit before sensitive unit 6 and core unit 7".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:health-grades-3-to-5": {"docs/courses/health-grades-3-to-5/frame.md": "f3aa8efd81d53259"}} -->
