STATUS: PASS
Line: unit health-grades-3-to-5 7

Read cold: docs/courses/health-grades-3-to-5/s07.md in full with its plan_facts.py view, against the frame (Units row 7, Sensitive units and leave-out rule, Sensitivity reads, the year-end check's "never units 6 or 7"), the scope and sequence (Unit 7, end-of-unit checks with "practiced, not scored", Readiness and retrieval), days.csv days 27, 28 and 30, the progression row g3-sh-respect-all-people with one hop to g2-meh-people-are-different and g4-sh-body-changes, and the health STANDARD section 5 exception (owner decision 2026-12-03), APPROACH, lens and UNIT-PLAN. The day list matches days.csv word for word. The unit is core, owns no indicator, and practices S4.5.2 and ~S4.5.4. Its removable section has a leave-out note before it, a family note in both languages sent on day 23, the disclosure steps, a supervised alternative, and no puberty, body or relationship-history content. The day 28 check never samples that section. Timing fits: day 27 is 5 + 7 + 6 + 3 + 3 + 3 + 3 = 30, day 28 is 3 + 20 + 3 + 4 = 30, and day 30 is 3 + 5 + 17 + 3 + 2 = 30. Verdict as found: no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:43 | SOFT | check | The scope asks unit 7's check to say "practiced, not scored". The plan says only "The unit owns no NHES indicator." | Add "Codes are practiced, not scored." |
| s07.md:27 | SOFT | safety | The crisis line is named without its number (988), so a parent at home has the name but no way to call. | Write "the 988 Suicide & Crisis Lifeline". |
| s07.md:27, 100 | SOFT | house rule | Organization names appear in the body (Family Equality, Generations United, and the hotline's own domain). The frame names sources by kind. | Name them by kind ("a national LGBTQ family organization", "a national intergenerational organization") and keep the links. |
| s07.md:50 | SOFT | item | Item 4 is a pick-one where only one option does not act on Tavi's flag, so it can be passed by elimination. Item 5's reason carries the real evidence. | Make one wrong option a polite non-bargain that still acts, or score item 4 with item 5. |
| s07.md:82 | SOFT | response | The "Window Display" line mixes a change of plan with a no ("Now I'd rather draw stars. No, please leave my moon here"), so it is hard to follow. | Split it into two short lines by two speakers. |
| s07.md:92 | SOFT | family note | Field 9 holds the full note, but UNIT-PLAN asks for a one- or two-sentence summary, with the note itself in family.md. | Move the full text to family.md when it is made. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none. Generator notes (scripts/unit_skeleton.py, not faults in s07.md):
1. Field 2 says "~NHES.S4.5.2: owned and assessed in this unit on its unmarked days". This is wrong. Unit 4 owns S4.5.2, and the day 28 note says "practiced, not scored: this unit owns none". The generator should read that note, or the frame's "owns no indicator".
2. Field 2 says ~NHES.S4.5.4 is "owned and assessed in unit 12, 13, 14, 20, 21". Only unit 12 owns it; units 13, 14, 20 and 21 practice it.
3. The readiness table gives g2-meh-people-are-different as "this course, last day 20". In days.csv the row is retrieved on days 5, 18 and 27.
For the layers below: none found (section files not opened).

Checked:
- Day list word for word against days.csv; days, kinds, goals, codes, HBOs.
- Frame row 7 and the STANDARD section 5 exception: leave-out note first, family note on day 23, removable passage with an alternative, no puberty or body content, check never samples the section, not sampled at day 29.
- Disclosure steps, the teacher's own views note, character cases only, no child describes their own family.
- Progression row and one hop each way (unit 14 on day 57, unit 12 on day 50).
- Minutes on days 27, 28 and 30.
- Items: one ask each, new cases, a meets and a miss for each, card withdrawn on day 27 before the exit, one facts-in-use item per fact, a valuing item scored on its reason.
- APPROACH fields: HBOs, three objectives, listening steps, facts with source, situations, seven words, frames, two self-checks, home task in both languages.
- No em dashes, US spelling, "Curio Class" in full.
- unitplan.py check: PASS on s07.md.

Not checked: section plans, days, items. The HECAT SH page numbers were not opened.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-3-to-5:7": {"docs/courses/health-grades-3-to-5/s07.md": "daa2ae6d2c686ee6"}} -->
