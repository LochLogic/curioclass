STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 6

Read cold: s06.md in full with its plan_facts output, the frame row for unit 6 (line 277) and every frame line naming it (review SI list, seams lines 206 and 219, claim chart line 263, host table line 361, grade 9 checks), the scope and sequence unit 6 section, rule 2 table and grade 9 checks, days.csv days 100 to 116, progression rows g9-la-argue, g9-si-argue, g8-la-argue, g8-si-argue and g10-la-argue, the ELD approach, lens, rubric, UNIT-PLAN fields, DEFAULTS, and the three WIDA ids in wida-2020-words.txt. The host unit was confirmed in ELA grade 9 s06.md ("Should school start later? Teen sleep, data and argument"). The plan agrees with the layers above on days, kinds (4/2/8/2/1), the single section, retrieval on days 101 and 107, codes per day (SI only on 104 and 110, none on the check days), frame withdrawal days (5 and 6 after day 104, 3 and 4 and the 1 and 2 cloze on 113), the change of audience (112), the talk about language and self-check (113), the host-teacher note, the sensitivity line on teen sleep and the year-end check. The end-test editorial is new (no reuse found in docs/ or data/). One FIRM was found: the header title read "Unit 6: Unit 6" in place of the frame and scope name. Fixed. Verdict as found: FAIL on the header; after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:1 | FIRM | header against frame | The title was "# Unit 6: Unit 6"; the frame (line 277) and scope name the unit "Judging the case for later start times" | Title changed to "# Unit 6: Judging the case for later start times" |
| s06.md:3 | SOFT | leftover | The skeleton's instruction comment is still in the file | Delete the comment line |
| s06.md:68, 75 | SOFT | item cueing | Items 2 and 3 name the forms to use (although, may or might), so they measure the form on cue rather than its choice | Ask for "grant a fair point and limit how sure you are" and let the look-fors name the forms |
| s06.md:84 | SOFT | sample | The level 1 and 2 "not yet" sample for item 1a, "Friday lunch.", is the current practice, not an objection or detail as letter A describes | Use "Sorting can begin Wednesday." (A) |
| s06.md:112 | SOFT | exits | Exits are only shapes in the goal map with no fresh cases or sample answers (unit 5 gives them); the section plan must write them all | Add a fresh-case table like unit 5's, or leave it to section 6.1 |
| s06.md:59 | SOFT | reading | The end-test editorial is read aloud once; the taught days read twice | "Read twice aloud" |
| s06.md:138 | SOFT | tools | "Tools: None" while days.csv day 101 names optional passage audio; the paper path covers it | Add "Passage audio on 101 (light, optional), paper path: read twice" |
| s06.md:154 | SOFT | source | The host op-ed and government page are "source to check: neither original seen"; acceptable, but the days cannot quote lines until checked | Name the ELA unit 6 text titles once the ELA plan is read |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: Section plan 6.1, when written, must supply the fresh exit cases with sample answers that this unit plan leaves as goal-map shapes.

Late leans: none of the listed late or overlap leans fall in unit 6 (g9-la-argue's hosts e9-w-argument and e9-ri-argument-evaluate are alongside, as the frame host table says).

Checked:
- Header, days 100 to 116, weeks 20 to 24, kinds 4/2/8/2/1, section 6.1, 45-minute days
- Day list against days.csv (unitplan.py check passes it)
- Codes and skills per day, progression rows and handoffs (g8-la-argue, g8-si-argue in; g10-la-argue, g10-si-argue out; course day 224 recomputed)
- Retrieval only (no readiness check placed), day 101 (4+3+3=10 minutes) and day 107 (three minutes), the rows the retrieves column names
- Frame withdrawal days against the frame entry points and the g9-la-argue and g9-si-argue rows
- End test: interpretive, talk and writing parts at three entry points, look-fors and two samples per level and item, accommodations, move-up rule; day 114 (8+36+1=45), day 115 (2+24+17+2=45), 10 trios of 6 minutes (1+3+1+1), matching the days.csv note
- Marking time (30 x 3 = 90 minutes) and respond day 116 (5+32+8=45), at most four groups
- Error register reasons and remedies, sources marked from memory
- APPROACH fields 1 to 10, host-teacher note, family note in English and Spanish, sensitivity (no task on a student's own sleep, work hours or home), disclosure steps
- Spanish notes: aunque and although not cognates; preciso and precise
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md line 1: title "Unit 6: Unit 6" changed to "Unit 6: Judging the case for later start times".
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:6": {"docs/courses/english-language-development-grades-9-to-12/s06.md": "3f113de7ac5d3abe"}} -->
