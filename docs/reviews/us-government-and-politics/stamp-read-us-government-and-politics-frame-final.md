STATUS: PASS
Line: frame us-government-and-politics (trusted final read)

Read docs/courses/us-government-and-politics/frame.md in full against its frames.csv and course-list.csv rows, the 19 gov- rows in data/progressions/social-studies.csv (none excluded in social-studies-excluded.csv), every row that assumes into or hands on to them (one hop), DEFAULTS.md, the social studies lens, the AGENTS.md rules, and the MA 2018 GOV/NML codes named. As found, the read was FAIL on two FIRM faults. (1) Three seam rows put a readiness check on a unit's first day (days 7, 38 and 56). That contradicts the frame's own rule (line 13: "a readiness check before its unit opens") and the row notes for gov-ideals-gap and gov-rights-cases ("before it opens", "given before the unit opens"). (2) The models table gave the wrong origin for branches-of-government. Both are fixed in frame.md. Counts, placement, seams, standards, facts and safety controls are otherwise sound.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:95 | FIRM | internal contradiction / layer above | "readiness check, day 7": day 7 is unit 2's first day, but line 13 and gov-ideals-gap's note put the check before the unit opens | "readiness check in day 6's last ten minutes, before the unit opens; reteach station day 12" (done) |
| frame.md:101 | FIRM | internal contradiction / layer above | "readiness check, day 38": day 38 is unit 5's first day, but gov-rights-cases says the check is "given before the unit opens" | "readiness check in day 37's last ten minutes, before the unit opens, last used in grade 10" (done) |
| frame.md:105 | FIRM | internal contradiction | "readiness check, day 56": day 56 is unit 7's first day, which breaks line 13's rule | "readiness check in day 55's last ten minutes, before the unit opens; reteach station day 56" (done) |
| frame.md:124 | FIRM | claim the source does not support | branches-of-government is said to come from "grade 4 (ss4-national-capital)", but ss4-national-capital already has it as model_in. The first row to put it out is ss3-state-constitution (grade 3) | "grade 3 (ss3-state-constitution), built in grades 4, 5 and 8" (done) |
| frame.md:20-22 | SOFT | labeling | Three of the five "taking days for additions with no home code" now have a home in a row: ideology and socialization in gov-foundations, apportionment and redistricting plus the bill path in gov-checks-balances, and the electoral vote rule and state voting rules in gov-parties-elections. The day count is unaffected | Relabel them as riding inside those rows, or keep them as extra depth and say so |
| frame.md:86 | SOFT | precision | "with grade 7": no grade 7 row is assumed | Drop "grade 7 and" |
| frame.md:115 | SOFT | internal consistency | The deliberation thread is said to end in "Units 2 and 9", but line 77 has units 2, 4 and 9 running deliberation | "Units 2, 4 and 9" |
| frame.md:116 | SOFT | internal consistency | The news/media literacy thread is said to end in "Units 5, 6 and 8", but unit 9 carries NML.T5.4 and T5.5 | "Units 5, 6, 8 and 9" |
| frame.md:77 | SOFT | paper path | The "structured online exchange" (from gov-ideals-gap) sits uneasily with line 60, "no day needs a student account" | Say that the online exchange runs on a shared device or an adult's account, with a printed exchange on the paper path |
| frame.md:150 | SOFT | clarity | Check 1 says unit 4's skills are asked on units 1 to 3 content, yet its task is an argument on how the branches balance, which is unit 4 content | State that the branch-balance argument is built from unit 2 and 3 texts (Federalist 51, McCulloch) |
| frame.md:96 | SOFT | precision | The seam says "one-lesson reteach", while gov-federalism's note also says "combined ten-minute reteach on day 17" (the row holds both) | Name "day 15's last ten minutes; reteach station day 17" |
| frame.md:136, 143 | SOFT | runnability | Units 1 (6 days) and 8 (8 days) are tight for their content plus a taking day or a report and an editorial, but they can run | Watch at the unit plans |

Counts: 4 FIRM, 8 SOFT.

For the layer above:
- gov-federalism (social-studies.csv): the note says both "students who miss it get a one-lesson reteach" (handoff kind) and "the combined ten-minute reteach on day 17". Suggested change: replace the handoff-kind clause with "students who miss it get the combined reteach station on day 17". This is not a FIRM for the frame.

For the layers below:
- scope-and-sequence.md line 129 proposes folding the Commerce Clause day (18) into day 17. If that is taken, the frame's "Commerce Clause cases (1, unit 3)" taking day and the 5-of-7 count change.
- Unit plans should note that ideology and socialization, apportionment and redistricting, and state voting rules are now row content, not additions (see the SOFT on lines 20-22).

Checked:
- frames.csv row: 9 units, 80 days, 50 minutes, 5 a week, 16 weeks, fall. Unit days 6+9+7+13+9+9+8+8+7 = 76, plus 4 check days = 80 = 16 x 5.
- Unit ranges: 1-6, 7-15, 16-22, 23-35, check 36-37, 38-46, 47-55, 56-63, 64-71, check 72-73, 74-80. Every day reference falls in range after the fixes, and they match the scope and sequence readiness table. Week references: unit 2 is weeks 2-3, unit 6 weeks 10-11, unit 8 weeks 13-15.
- All 19 gov- rows are placed exactly once (2, 2, 1, 4, 2, 3, 2, 2, 1). No gov- rows assume each other. Every assumes and every hands_on into gov- (23 rows from grades 8 to 10) appears in the seams. Nothing is excluded at grade 12.
- Standards: MA.GOV T1.1-T5.8 and NML codes each sit in their row's unit. T2.8a-f, T2.10a-d and T4.6a-e exist and match their text. The claimed C3 ownership matches the rows (D2.Civ.1, 2, 4, 5, 6, 7, 9, 11, 13; D4.8). D2.Civ.8 is grade 9, D2.Civ.10 grade 10, D2.Civ.12 us2. NML in US History I matches (T1.5, T2, T3.2, T4.1-4.3). The CCSS literacy codes match the row notes.
- Models table: model_in equals model_out for every row. Unit firsts and reuses match. Origins checked: kindergarten and grade 2 are right; the grade 3 origin was fixed.
- Facts: Worcester 1832, McCulloch 1819, Youngstown 1952, Betts 1942, Gideon 1963, Schenck 1919, Brandenburg 1969, Plessy 1896, Brown 1954, Gobitis 1940, Barnette 1943, Near 1931, Pentagon Papers 1971, Sedition Act 1798, Citizens United 2010, the court plan 1937, the Saturday Night Massacre 1973, Massachusetts 1780, more than 570 recognized nations, and the Medicine Creek successor tribes (Nisqually, Puyallup, Squaxin Island).
- Prior meetings: Federalist 51 and Brutus No. 1 in grade 8 unit 2. Barnette and Gobitis in ss8-court-research. Brown in ss5. Plessy in us1-jim-crow. Schenck in us1-wwi. Gideon and Betts are taught nowhere earlier. Cherokee removal appears in grades 2, 3 and 5.
- Safety controls match the row notes: no family voting or status questions, an opt-out civic action, adult-mediated contact, no student account, mock hearings that cast no victims or perpetrators, and parties compared on their own platforms.
- Cross-subject: the ELA and math row ids exist, and the ELA 11 weeks 7-11 founding unit is confirmed.
- No em dashes and no product names. frame.py check: 0 failures.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:95 now reads "Unit 2, gov-ideals-gap: readiness check in day 6's last ten minutes, before the unit opens; reteach station day 12".
2. frame.md:101 now reads "readiness check in day 37's last ten minutes, before the unit opens, last used in grade 10".
3. frame.md:105 now reads "Unit 7, gov-world-affairs: readiness check in day 55's last ten minutes, before the unit opens; reteach station day 56 (last used in grade 10)".
4. frame.md:124 now reads "branches-of-government | grade 3 (ss3-state-constitution), built in grades 4, 5 and 8".
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:us-government-and-politics": {"docs/courses/us-government-and-politics/frame.md": "495a82d6b29efa7e"}} -->
