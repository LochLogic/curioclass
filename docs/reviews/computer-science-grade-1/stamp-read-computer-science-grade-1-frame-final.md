STATUS: PASS
Line: frame computer-science-grade-1 (trusted final read)

Read docs/courses/computer-science-grade-1/frame.md in full against its frames.csv and course-list.csv rows, the 15 grade 1 rows of data/progressions/computer-science.csv (with the kindergarten and grade 2 rows they assume or hand on to, one hop), the lens, STANDARD.md, APPROACH.md, the edges file, the AGENTS.md read rules and the 16 E1 statements. The frame agrees with frames.csv (5 units, 32 days, 30 minutes, 1 a week, 32 weeks, year), places every owned row exactly once, and its seams, handoffs, models and standard codes match the rows. As found, the read FAILED on two FIRMs: the end-of-unit sittings of unit 1 (day 5) and unit 5 (day 31) asked each child for three and two spoken answers, against the frame's own Evidence rule (one spoken answer a child in the sitting, a second heard earlier in partner work) and beyond the 30-minute sitting's time; unit 5 has no later teaching session in which to hear its second spoken item. Both are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-1/frame.md:235 (Units, unit 1, End-of-unit day 5) | FIRM | cannot run in its minutes; contradicts Evidence | Day 5 has three spoken items (HW-11 "purpose said aloud", IM-13 "saying why", SE-12 "saying what to do"), but Evidence allows one spoken answer a child in the sitting (about 20 seconds, five groups of six), with a second heard earlier in partner work and named in the cell. Three spoken items for 30 children need about 30 minutes | HW-11 on paper (part matched to its name and job cards, read aloud); SE-12 the one spoken item; IM-13 heard in the partner work of sessions 3 and 4, fifteen children a session; Evidence bullet updated to match (lines 98 to 101) |
| docs/courses/computer-science-grade-1/frame.md:239 (Units, unit 5, End-of-unit day 31) | FIRM | cannot run in its minutes; contradicts Evidence | Two spoken items (CE-16 "say who uses one", HI-14 "say one difference"); HI-14 is taught in session 2, the unit's last teaching session, so it cannot be heard earlier as Evidence requires | HI-14 becomes a paper choice: "circle, on the after card, one thing that is different (E1-SOC-HI-14, on paper; CE-16 is the one spoken item)", which is Evidence's form for a "compare" id |
| frame.md:23 | SOFT | precision | "unit 3 owns four programming rows with device versions": g1-changing-things is an unplugged row with no device version (session 1 is unplugged) | "three programming rows with device versions and one unplugged sort" |
| frame.md:16 | SOFT | precision | "a session opens with a three-minute retrieval task from the second session on": APPROACH.md says check sittings open with settling and instructions instead | add "(a check sitting opens with settling instead)" |
| frame.md:235 (unit 1 session 3) | SOFT | order | The teacher's sign-out is shown in session 3, a session before session 4 teaches what signing out is for (g1-keep-safe) | Name it as a first look, or show it again in session 4 |
| frame.md:244 (year-end check) | SOFT | consistency | E1-DAT-IM-10 spoken item "about 25 seconds a child" against Evidence's "about 20 seconds"; still fits about 3 minutes a group | Say "about 20 to 25 seconds a child" in Evidence, or keep 20 here |
| frame.md:244 (year-end check) | SOFT | weaker exit | E1-PRO-RD-06, an "explain" id, is sampled by circling a picture | Acceptable as a sample; note that the scored record is unit 3's spoken item |
| frame.md:239 (unit 5, Why this unit) | SOFT | wording | "so it can follow the year-end check, which the core check weeks 29 to 32 hold at week 27" reads garbled | "so it can follow the year-end check, which sits in week 27, before the core check weeks 29 to 32" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none
For the layers below:
- The scope and sequence's day rows for days 5 and 31 and unit 1 sessions 3 and 4 need the new evidence plan: HW-11 on paper, SE-12 spoken at day 5, IM-13 heard in sessions 3 and 4 partner work; HI-14 as a paper choice at day 31. Not opened; confirm it matches.

Checked:
- frames.csv row 10: 5 units, 32 days, 30 to 30 minutes, 1 a week, 32 weeks, year; course-list rows `grade:1`.
- Unit days 6 + 6 + 8 + 4 + 4 = 28, plus 2 checks and 2 respond days = 32; teaching sessions 4 + 6 + 6 + 4 + 2 = 22; day numbering (unit 1 days 1 to 6, unit 2 7 to 12, check 13, respond 14, unit 3 15 to 22 with check 21, unit 4 23 to 26, check 27, respond 28, unit 5 29 to 32 with check 31) agrees with every day and week reference and with calendar.csv.
- All 15 grade 1 rows placed once; 16 E1 ids, each existing in csta-2026-ids/statements, none partial, no Specialty id claimed; look-fors fit the statements' verbs.
- Every kindergarten row's hands_on names the row in the seam table and every grade 1 assumes matches; every grade 2 assumes cell names the handed-on row; model_out cells name only the five models carried, all with grade 2 model_in.
- Intra-grade order: g1-code-sequence (unit 3) after g1-split-task (unit 2), as its notes require; trace before fix before modify before make in unit 3.
- Device sessions 5 of 32, about 82 device minutes, 27 of 32 away (about 0.84); costs 3 + 4 + 8 + 5 + 2 = 22.
- Calendar: week 13 shared with library grade 1 check, week 27 with health K to 2 and theater K to 2 checks; math grade 1 unit 1 days 1 to 16 (weeks 1 to 4), unit 6 days 111 to 128 (weeks 23 to 26).
- Safety and privacy lines match the rows: no real accounts or child-made passwords, floor grid with eyes open, no data about named children, food, pets, homes or bodies; "If a student tells you something" exists in health APPROACH.md.
- Base text lesson and unit titles and counts (12 units, 72 lessons in key stage 1) are plausible; the license line is left pending the store folder as the frame says.
- `python -X utf8 scripts/frame.py check`: computer-science-grade-1 0 failures (one Pending marker note).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Unit 1 day 5 (Units table, unit 1 cell): now "End-of-unit (day 5): a new part-and-job card match on paper, each pictured part matched to its name card and its job card, read aloud (E1-SYS-HW-11); a new pretend login card, circling what stays secret and the sign-out button, and saying in the spoken group what to do if asked for it (E1-SYS-SE-12, the one spoken item); E1-SYS-IM-13 (from a new rule scene, why the rule matters and what happens to self and class if it is broken) is heard during the partner work of sessions 3 and 4, fifteen children a session, after session 1 taught it, and recorded with day 5; respond day 6." The Evidence bullet drops E1-SYS-HW-11 from the spoken list and adds "E1-SYS-HW-11 is met on paper, each pictured part matched to its name card and its job card, read aloud."
2. Unit 5 day 31 (Units table, unit 5 cell): now "lay a new activity's before and after cards in order and circle, on the after card, one thing that is different (E1-SOC-HI-14, on paper; CE-16 is the one spoken item)".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-1": {"docs/courses/computer-science-grade-1/frame.md": "848f11954a915b2a"}} -->
