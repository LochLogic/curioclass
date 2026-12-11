STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 11

Read cold: s11.md in full with its facts view (plan_facts.py), against the frame's unit 11 row, seams, models carried, course-level checks and ELA grade 4 cross-subject rows; the scope's unit 11 section and grade 4 year map; days.csv days 196 to 213 (and 232 to 234); progression rows g4-la-inform and g4-si-inform with one hop to g3 and g5; the ELD approach, lens, rubric, UNIT-PLAN fields and the AGENTS.md read bullets; the host texts "Bodies That Protect" (g4-u2-01) and the ELA unit 1.5 "Four-part essay for inspection". The day list, kinds, codes, help-withdrawal days, retrieval day, host, change of audience, self-check, assessment and respond day all match the layers above, and the host quotations check out. One FIRM was found: two of the owned SI Inform parts were evidenced only by the day 204 practice card, with no written feedback and revision before scoring (UNIT-PLAN field 5). It is fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:17, 46, 62-66 | FIRM | ladder gap / rule 5 | Field 2 assigns two parts of the owned WIDA.ELD-SI.4-12.Inform ("sort a stated fact, an inference and an open question"; "report what is shown and what is inferred") to the 204 plan card. Field 5 calls that card "kept practice evidence" with spoken feedback only, gives no revision, and has no table row scoring it. UNIT-PLAN field 5 counts work from an earlier day only after written feedback and a chance to revise. | Done: line 46 now has one written feedback line on the card, a revision of one line on 208 (3 of the text-work minutes), marking on 211 and "never scored unrevised". Line 65 adds a field 5 row for the two parts. Line 131's marking time goes from 45 to 55 minutes (adds 30 × 20 seconds for the cards). |
| s11.md:56 | SOFT | item design | The talk card's reminders ("click vane, stiff tab, sound against ridge") supply the kind and the detail that T1 and W2 look for, so the content is given and only the sentence form is tested. | Reduce the reminders to the term alone ("click vane"), or accept this as a word bank and say so. |
| s11.md:92 | SOFT | time | T1 to T3 (introduce and define, a plan with two roles, a clarification and an action) in about one minute a student is tight: 38 interview minutes for 30 students is about 1.3 minutes each. It fits the frame's "about a minute", but there is little slack. | Let the teacher drop T1 for students already heard on T1 in the day 211 reading part, or name a fallback (finish on day 213). |
| s11.md:110 | SOFT | exit | The day 206 exit has two asks (write the line, and tell a partner what changed). | Keep the written line as the exit and make the partner talk part of the practice. |
| s11.md:120 | SOFT | error register | Letter A joins two claims with "or": paragraph order read as steps, and details put under the wrong subtopic. The repair is shared, so this is borderline under "one mistake per letter". | Split A into A (order read as steps) and a new letter (misgrouped detail), or reword A as one misconception. |
| s11.md:29 | SOFT | seam | "The text map feeds unit 14's claim chart on 254": day 254 retrieves g3-la-inform, not this unit's row. | Write "unit 14 uses the text map as its model_in (frame, models carried)" with no day. |
| s11.md:137 | SOFT | supplies | "Use scrap paper for cards and posters" sits beside days.csv's "printed word cards ... on card stock, reused across the year". | Write "If card stock runs out, use scrap paper for posters." |
| s11.md:9 | SOFT | host timing | The 199 Language Dive uses the camouflage section, which ELA first reads on host day 43 (band 203), so ELD meets it four days early. It runs, since ELD reads the passage aloud. | Add "ELD reads this paragraph aloud; ELA reads the section on host day 43." |

Counts: 1 FIRM, 7 SOFT.

For the layer above:
- Frame unit 11 row, days.csv day 198 goal (and the scope arc): "give and follow directions for the expert group's task". ELA grade 4 forms its expert groups on host day 51 (band day 211, an assessment day), after unit 11's teaching days. Suggested change: "the ELD group's task" in place of "the expert group's task" for unit 11, or a note that the ELD groups stand in for ELA's expert groups until host day 51.

For the layers below: none (no section plan for 11.1 was opened).

Generator notes (scripts/unit_skeleton.py facts view, not faults of the unit):
- The field 5 skel prints two "Time" lines ("3 rows below to sample" and "2 rows below to sample").
- The field 4 skel lists only g3-la-inform, but days.csv day 197 retrieves g3-la-inform and g3-si-inform.

Late leans:
- g4-la-inform leans on ela:e4-text-structure (overlap): (d) stands as written. Days 196 to 198 work from ELA unit 1's informative writing, and ELD teaches structure itself from day 199, alongside ELA from host day 39.
- g4-si-inform leans on ela:e4-presenting (overlap note): (d) stands as written. ELA teaches it in week 7, before unit 11 opens in week 8.

Checked:
- Day list against days.csv (word for word, via unitplan.py), kinds 5/4/6/2/1, codes per day, school days.
- Help withdrawn: levels 5 and 6 LA after 202 and SI after 189; levels 3 and 4 on 208; levels 1 and 2 cloze off before 211, bank kept.
- Retrieval on 197 (10 minutes, 2 + 5 + 3); field 4 first line "Retrieval only:".
- End-of-unit assessment: the new invented text ("rill moth" is not found elsewhere in docs/ or data/); items I1 to I3, T1 to T3 and W1 to W4 against the key; look-fors and two samples per item and per entry point; accommodations; how a student moves entry point.
- Time: day 211 (2 + 4 + 7 + 15 + 2), day 212 (2 + 3 + 23 + 2), 204 (2 + 4 + 8 + 8 + 5 + 3), 197, 213 (3 + 16 + 8 + 3); marking 55 minutes after the fix.
- Host quotations against g4-u2-01 (camouflage and armor definitions, "covering", the bands) and the u01-5 faulty essay.
- Field 3: seams and days 232/233, 274, 368, 383/384; host-teacher note.
- Family note in English and Spanish; sensitivity lines; APPROACH unit fields 1 to 10.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s11.md field 5 "Kept practice evidence" (line 46): written feedback on the 204 plan card, revision on 208, marking on 211; a new field 5 table row (line 65) scores the two SI Inform plan-card parts; field 7 marking time corrected to 55 minutes (line 131).
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:11": {"docs/courses/english-language-development-grades-3-to-5/s11.md": "20d47428407fe3f7"}} -->
