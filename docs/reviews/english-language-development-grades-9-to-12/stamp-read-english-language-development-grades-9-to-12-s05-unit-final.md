STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 5

Read cold: s05.md in full with its plan_facts output, the frame row for unit 5 (line 276) and every frame line naming it (review SI list, seams lines 205 and 217, claim chart line 263, host table lines 368 and 369, grade 9 checks), the scope and sequence unit 5 section, rule 2 table and grade 9 checks, days.csv days 84 to 99, progression rows g9-ma-argue, g9-si-argue, g8-ma-argue, g8-si-argue and g10-ma-argue, the ELD approach, lens, rubric, UNIT-PLAN fields, DEFAULTS, and the three WIDA ids in wida-2020-words.txt. Host facts were confirmed in Algebra I s05.md (day 84 counter comparison, 20 plus 5 and 2 doubling, 45 and 64 at round five) and s03.md (day 55 causal evidence). The plan agrees with the layers above on days, kinds (4/2/7/2/1), the single section, retrieval days 85 and 91, frame withdrawal days (5 and 6 after day 88, 3 and 4 and the 1 and 2 cloze on 96), the change of audience (95), the talk about language (96), the host-teacher note and the course-level checks. Every number in the hook, model, practice, exits and end test was recomputed and is right. One FIRM was found: end-test items 4 and 5 on day 97 were coded ~WIDA.ELD-SI.4-12.Argue, which days.csv does not list on day 97 (or 98); unit 5 is an SI review unit and days.csv codes SI only on day 88. Fixed. Verdict as found: FAIL on one code fault; after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:83-84 | FIRM | codes per day | Items 4 and 5 (day 97) were coded ~WIDA.ELD-SI.4-12.Argue; days.csv day 97 codes only the two MA Argue ids (SI appears only on day 88), so the item contradicts the day's codes | Recoded both to ~WIDA.ELD-MA.9-12.Argue.Expressive, part labels now "(SI review move)"; field 2 SI bullet (line 30) says the move is taught day 88 and heard inside the math talk task under the math Expressive id. What the items test is unchanged |
| s05.md:80 | SOFT | one ask | Item 1 asks three things (pick the claim, label each column, mark evidence) | Keep "Mark whose growth claim fits and show the evidence for each column" as one ask |
| s05.md:80-81 | SOFT | elimination | Items 1 and 2 are both two-way picks with Brook right in both; a student who gets 1 can guess 2. The written contrast carries the judgment, so it stands | Make one claim right on growth and the other right on cause in a later revision |
| s05.md:143 | SOFT | time | Day 85 gives 10 of the 12 talk minutes to retrieval, leaving about 2 for talk on the new model before the exit | Take the retrieval minutes from application on day 85 instead |
| s05.md:145 | SOFT | time | 15 pairs at 30 seconds each gives each student about 15 seconds for a spoken exit; tight but possible for one sentence | Note that written exits replace spoken ones on written days |
| s05.md:157 | SOFT | wording | Day 92 exit "A added a fixed amount" relies on the hook's counter A without naming it | "Counter A from day 84 added a fixed amount" |
| s05.md:40 | SOFT | wording | "Suggested day 80 handoff for the unwritten page is 'Tomorrow we revisit earlier work.'" says little a teacher can use | Name the retrieval (claim chart and concession frame) in the handoff |
| s05.md:185 | SOFT | tools | "Tools: None" while days.csv day 85 names optional passage audio; the paper path (read twice) covers it | Add "Passage audio on 85 (light, optional), paper path: read aloud twice" |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: Section plan 5.1, when written, should carry the SI build and question moves under the MA Expressive id on days 97 and 98 (as days.csv codes them), not under ~WIDA.ELD-SI.4-12.Argue.

Late leans: none of the listed late or overlap leans fall in unit 5 (g9-ma-argue's hosts, alg1-correlation-causation and alg1-linear-vs-exponential, are retrieved and alongside, as the frame host table says).

Checked:
- Header, days 84 to 99, weeks 17 to 20, kinds 4/2/7/2/1, section 5.1, 45-minute days
- Day list against days.csv (unitplan.py check passes it)
- Codes and skills per day, progression rows and handoffs (g8-ma-argue, g8-si-argue in; g10-ma-argue, g10-si-argue out; band days 192 and 224 recomputed)
- Retrieval only (no readiness check placed by frame or scope), days 85 and 91 as the retrieves column names
- Frame withdrawal days against frame entry points and the g9-ma-argue row
- All hook, model, practice, exit and end-test numbers (linear by 5, 6, 12, 13; doubling, tripling, quadrupling)
- End test: interpretive, talk and writing parts at three entry points, look-fors and two samples per level, accommodations, move-up rule; day 97 (3+8+3+30+1=45) and day 98 (1+30+2+8+3+1=45), 10 trios of 6 minutes, matching the days.csv note
- Respond day 99 (4+32+7+2=45), at most four groups
- Teaching day (3+9+12+10+10+1=45) and exits (15 x 0.5 + 2.5 = 10)
- Error register reasons and remedies, sources marked from memory
- APPROACH fields 1 to 10, the host-teacher note, the family note in English and Spanish, the sensitivity lines
- Spanish cognates (correlación, causalidad) and the false friend actual
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 5, items 4 and 5: code ~WIDA.ELD-SI.4-12.Argue changed to ~WIDA.ELD-MA.9-12.Argue.Expressive, labeled "(SI review move)"; field 2 SI bullet updated to say where the move is heard and under which id.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:5": {"docs/courses/english-language-development-grades-9-to-12/s05.md": "698af86654d79c6a"}} -->
