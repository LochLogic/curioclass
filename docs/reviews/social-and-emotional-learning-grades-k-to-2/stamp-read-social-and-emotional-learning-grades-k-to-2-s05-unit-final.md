STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 5

Read docs/courses/social-and-emotional-learning-grades-k-to-2/s05.md in full with plan_facts.py, against the frame's unit 5 row and every line naming the unit, the scope's unit 5 section and course-level checks, days.csv days 38 to 53, the eight kindergarten progression rows (and their grade 1 hands_on days), health's k-s-trusted-helpers row, CASEL codes, APPROACH, the lens, UNIT-PLAN and AGENTS read rules (no DEFAULTS.md exists for this course, and the plan claims none). As found, the plan was sound on day span, sections, kinds, retrieval rows, skill arc, safety and sensitivity controls, timing and the APPROACH fields. It had one FIRM: items 1 and 2 (SO6, RS9) were scored as whole-class end-of-unit page items on day 48, the observe day. The frame says the page is taken in the Check session, and days.csv puts only the RS5 watched rehearsal on day 48. Day 48 is also the day the card is withdrawn. This is fixed. The verdict as found was FAIL. After the fix, it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:52 | FIRM | assessed days vs frame | Items 1 and 2 are taken by the whole class as end-of-unit items on day 48 (Application, `observe`). The frame says "the pictured or scene page is taken by the whole class in the Check session", and days.csv day 48 marks only the RS5 rehearsal. | Done: items 1 and 2 are now day 48's exit evidence on the class sheet, with feedback before day 49 and not end-of-unit scores. Items 9 and 10 score the same parts in the Check. Nothing tests less: the day 49 page still has one prompt per sub-skill. |
| s05.md:71 | SOFT | item gives away | Item 11's read-aloud names both actions ("an Ampe pair and two children each tapping a cup"), so the stem gives the difference half. | Describe the pictures without naming the actions ("two pictures of two pairs playing"). |
| s05.md:66 | SOFT | one ask / reuse | Item 6 asks for two things (show the request and name the clue), and its library story-rug case is close to day 39's story-rug exit. | Use a new place (for example a quiet test table), and make the clue part of the look-for rather than a second ask. |
| s05.md:64 | SOFT | clarity | Item 4: it is unclear whether the child alternates the puppets' placements or the two children alternate. | Say "move Kai and Jo in turn", one child at a time. |
| s05.md:24 | SOFT | wording | "At home use the reporting and support route" reads oddly. | "A parent teaching one child at home uses health's home route in 'If a student tells you something.'" |
| s05.md:75 | SOFT | evidence wording | Day 47 Ampe drawings are kept "for the unit evidence", which reads as scoring a Fluency day. | "for the class sheet's day evidence". |
| s05.md:26 | SOFT | carried | "A coach may cue day 45's practice" falls on the day the card is withdrawn. | "A coach may cue in words, without the card, on day 45". |
| s05.md:152 | SOFT | sources | "Switch jobs after two rounds" and the marked spots are not clearly split between the source's play and the classroom adaptation. Field 10 has no explicit "no claim of effect" line. | Mark "switch after two rounds" as ours, and add "No claim of effect is made." |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: Section plans u05-*.md were not opened. They should treat items 1 and 2 as day 48 exit evidence (class sheet with feedback), not as end-of-unit scores.

Checked:
- Header days 39 to 50, weeks 20 to 25, sections and days, kinds (U3 F4 A3 C1 R1) against days.csv; the day list is generated and the checker matches it.
- Each day's goals, skills and codes; retrieval table rows against days.csv `retrieves` (39, 40, 42, 43, 46); the leave-out bridge on day 39 (10+7+3 = 20).
- Skill arc: model on 39/42/46, partners carry on 40/43-44/47, withdrawn on Application days 41/45/48.
- Items 1 to 11: look-fors, a meets sample and a miss sample with error letters; owners; taught before assessed; day 49 page has one prompt per sub-skill (8).
- Timing: days 39 to 47 4+4+9+3; day 48 2+2+3+1+10+2 with 12 pairs x 50 s = 10 min; day 49 2+3+12+3 with 8 x 90 s = 12 min; day 50 3+13+4; marking 60 + 240 slips at 8 s; short path and fold-in (day 44 into 45).
- Safety: movement days 40 and 47 (cleared floor, soft shoes, own spot), dares on the page, teacher voices every pressure, no child left out in role. Disclosure route on day 42. No clinical words. No child asked about culture. Health trusted-helper words match.
- Field 3 returns (days 53, 65, 86, 89, 100, 105, 111) against days.csv; family note EN/ES, leave-out ids; cue; fidelity checklist; self-check; costs.
- unitplan.py check: PASS on s05.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:52, field 5: items 1 and 2 are now day 48's exit evidence, not end-of-unit scores. The page stays in the Check session (items 4 to 11), and item 3's rehearsal spans days 48 and 49.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:5": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s05.md": "6c726bbdc567e1b2"}} -->
