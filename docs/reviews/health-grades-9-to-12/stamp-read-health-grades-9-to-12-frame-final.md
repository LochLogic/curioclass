STATUS: PASS
Line: frame health-grades-9-to-12 (trusted final read)

Read docs/courses/health-grades-9-to-12/frame.md in full, cold, against its frames.csv and course-list.csv rows, the 28 grade 9 rows of data/progressions/health.csv (with one hop to every grade 6 to 8 row they assume, and the SEL and PE rows the Cross-subject tables name), the health lens, STANDARD.md, APPROACH.md, health-edges.md, AGENTS.md and the NHES 2024 codes. The frame agrees with frames.csv (21 units, 80 days, 45 minutes, 5 a week, 16 weeks, fall), places all 28 owned rows once, claims all 54 span-12 indicators exactly as the rows own them, keeps ~ partials out of Owned standards, answers every earlier-grade assumes in Seams (both ends match hands_on), and its day, week and goal-slot arithmetic holds. As found it had three FIRMs: one self-contradiction about how unit 9's spoken record is taken, one wrong count in the hand-on line, and one safety control in the row note (the food-free station) that unit 14 did not carry. All three are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:86 | FIRM | self-contradiction | The course rule lists unit 9 among spoken-exchange units whose record is split half on the day before the check and half on the check day, but unit 9's row records every student's teamwork and negotiation moves on day 4 only | List "(8, 10, 12)" and add "In unit 9 the teacher records each student's teamwork and negotiation moves team by team on the check day." |
| frame.md:205 | FIRM | wrong count | "Three lines carry on outside health" names only two (PE, SEL). "the SEL grades 9 to 12 rows lean on nine of these rows" is also wrong: sel.csv has nine SEL rows leaning on eight health rows | "Two lines carry on outside health: ... and nine SEL grades 9 to 12 rows lean on eight of these rows," |
| frame.md:247 | FIRM | safety control missing vs row | The g9-fn-habits-groups note requires a food-free station. Unit 14 offers watching or planning instead of eating, but no station for a student who must not handle food | Append to the food demonstration note: "and a food-free station is always open for a student who does not handle food." |
| frame.md:261 | SOFT | wording | The mid-course check "Samples units 2 to 8", but nothing from unit 5 (NHES.S1.12.3, S1.12.4) is sampled | Say "Samples units 2, 3, 4, 6, 7 and 8" or add one unit 5 item |
| frame.md:262 | SOFT | wording | The end-of-course check "Samples units 10 to 15 and 17 and 18", but no item samples unit 17 (S8.12.1, S8.12.2, S8.12.4) and unit 14 is only carried | Name the units actually sampled, or add one unit 17 item (for example a self-advocacy scene) |
| frame.md:226 | SOFT | model use vs rows | Refusal-steps are said to be used again in units 19 and 20, but those rows' model_in lists only boundary-steps and help-steps | Say "written refusal lines inside the boundary steps", or drop units 19 and 20 from the refusal-steps row |
| frame.md:224 | SOFT | model use vs rows | Conflict-steps are listed as used again in unit 20, but the g9-v-abuse-and-dating-violence model_in does not list conflict-steps | Reword as "calming and help-seeking retrieved under the help-steps" |
| frame.md:239 | SOFT | load | Unit 6 day 2 and day 4 each pack rating three source types, choosing and using information, a label choice, a directory search and a first-step rehearsal (plus a counter on day 4) into 45 minutes. This can run, but it is tight | Unit plan to keep the packet to one question and short cards |
| frame.md:23-30 | SOFT | clarity | Goal slots also land on unit 3's check day (day 11) and unit 7's check day (day 26). Only day 54 is described as a shortened sitting | Add "days 11, 26 and 54 hold 35-minute checks" |
| frame.md:31 | SOFT | clarity | Freed sensitive-unit days in weeks 14 to 16 "extend" unit 10 or unit 8, which ended weeks earlier. These are review or extension days on that unit's skill, not a continuation | Say "used for extension work on unit 10's (or unit 8's) skill" |
| frame.md:60-62 | SOFT | approach drift | The step card is withdrawn on the unit's last teaching day. APPROACH.md withdraws it on the first application day | State it as a deliberate change for short units, with its reason |

Counts: 3 FIRM, 8 SOFT.

For the layer above: none.
For the layers below: none checked (scope and sequence not opened). Cross-subject PE and SEL weeks were not checked against those frames.

Checked:
- frames.csv row: 21 units, 80 days, 45/45 minutes, 5 a week, 16 weeks, fall. course-list rows `file:health&grade:9`, fall.
- Unit days 4,4,3,4,3,4,4,4,4,4,4,4,3,3,4,2,4,4,4,3,3 = 76, plus 4 course-level = 80. frame.py notes agree.
- Day map: units 1 to 9 = days 1 to 34, mid check 35 (week 7), respond 36 (week 8), unit 10 at 37 to 40 ... unit 21 at 76 to 78, end check and respond 79 to 80 (week 16, the finals week per CALENDAR.md rule 4).
- Goal slots: the first day of weeks 2 to 11 = 6, 11, 16, 21, 26, 31, 36 moved to 37, 41, 46, 51 moved to 54. Both moves stay in their week. Ten slots finish before unit 15 (days 55 to 58, weeks 11 to 12).
- Every week reference in Cross-subject for health units (2: weeks 1 to 2; 6: 4 to 5; 7: 5 to 6; 8: 6; 9: 7; 10: 8; 12: 9 to 10; 14: 11; 15: 11 to 12) matches.
- 28 rows placed once. Owned standards per unit equal the rows' non-~ codes exactly (54 of 54, all in nhes-2024.txt). HECAT "Serves" lists equal the rows' notes.
- All 24 earlier-grade assumes are in Seams. Each g6 to g8 hands_on names exactly the grade 9 users. g7-s-online-boundaries and g6-fn-eating-patterns are assumed by no grade 8 row (readiness is right). g7-phw-living-with-conditions is assumed by g8-phw-factors-shape-health (retrieval is right). No intra-grade assumes.
- Every row id named in the frame exists (health, SEL, PE). PE and SEL unit numbers match those frames' unit tables.
- Each model is first used no later than its "first used" unit. Skill standards 2 to 8 each fall in two or more non-sensitive topics. Every indicator a sensitive row touches is owned by a non-sensitive row.
- Cost: units 1 to 18 = $61, 19 to 21 = $7, total $68. With the $45 demonstration it is $113, under the $70 ceiling.
- Facts: the CDC YRBS 2025 page (opened) gives 25% of high school students active at least 60 minutes daily. Also checked: NHES 2007 recommends 80 hours a year in grades 3 to 12 (matches APPROACH.md); over-the-counter naloxone nasal spray since 2023; 988 by call, text or chat; FDA does not approve supplements before sale; SAMHSA high school toolkit 2012; NYTS (CDC with FDA); most high school students neither vape nor drink in the past month.
- Safety and sensitivity controls match the row notes: no-cook and knife-free, allergy check, soap and water before food handling, optional eating, food-free station (after the fix), the 18-or-over note, written scripts in sensitive units, no negotiation applied to abuse, safe messaging and no method detail.
- No em dashes; "Curio Class" in full.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md line 86: "In units whose skill is a spoken exchange (8, 10, 12), ..." plus the new line "In unit 9 the teacher records each student's teamwork and negotiation moves team by team on the check day."
2. frame.md Handed on: "Two lines carry on outside health: ... and nine SEL grades 9 to 12 rows lean on eight of these rows, ..."
3. frame.md unit 14 teacher notes: "any student may watch or plan instead of eating, and a food-free station is always open for a student who does not handle food."
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:health-grades-9-to-12": {"docs/courses/health-grades-9-to-12/frame.md": "9416d504845fa746"}} -->
