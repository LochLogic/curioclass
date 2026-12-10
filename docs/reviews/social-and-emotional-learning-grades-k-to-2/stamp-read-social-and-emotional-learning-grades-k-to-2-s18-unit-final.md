STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 18

I read s18.md in full, with plan_facts, against the frame (the unit 18 row, seams and handoffs to grade 3, models carried, the safety, sensitivity and leave-out bullets, and the math lean), the scope and sequence (unit 18, the checks, the shorter path), days.csv for days 182 to 192, the eight g2 progression rows, SEL STANDARD (sections 5.6 and 5.8), APPROACH, the lens, UNIT-PLAN, health APPROACH, and the CASEL and AASL lines. The day list, kinds, retrieval rows, withdrawal days (184, 186, 190), observe on 190 and end on 191, the seven page prompts and the safety controls (gloves, checked area, no chemicals, glass and sharps left for staff, an indoor version, visits arranged by the teacher) all match. The minutes add up: day 190 is 4 + 5 × (30 + 5 × 24 + 6) s = 13 + 3; day 191 is 4 (sixth team 2:36) + 13 + 3; days 186 and 187 are 4 + 13 + 3; day 192 is 4 + 12 + 4; the short path is 2 + 15:36 + 2:24 and 1 + 13 + 6. I checked the cited Schools' Collection page (duchas.ie, vol. 0794 p. 164, Maureen Comiskey, Lucan): it describes skipping with two turners at school and at home, and is CC BY-NC 4.0, as the plan says. I found two FIRMs, both fixed. The read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:121 | FIRM | leave-out rule (frame Leave-out and Carry-out bullets; STANDARD 5.6) | The family note's leave-out line listed progression row ids instead of sub-skill ids and left out AASL.III.D.2, so a school that left the unit out would still claim AASL.III.D.2. | "List the sub-skill ids RD1, RD2, RD3, RD5, RD6, RD7, RS3, RS4 and AASL.III.D.2." Done. |
| s18.md:131 | FIRM | sensitivity control missing (frame Sensitivity reads; STANDARD 5.8) | The unit adds a cultural pick (Nell's two-turner rope game, Ireland) but did not list the places used so far. | Added: "Places used for a game or custom so far: Ghana (Ampe, unit 5) and Japan (acchi muite hoi, unit 11). Nell's way is one invented child's, never all of Ireland's." I confirmed by grep that Ireland is not used in any SEL band or in K to 2 PE or arts. Done. |
| s18.md:41-48 | SOFT | layout | Day 190's items 1 and 2 (RD5, RD7) are in the end-of-unit assessment table, but only the seven 191 page items are marked. It reads as if they are scored. | Label items 1 and 2 as practice for the exit, not scored. |
| s18.md:41,48 | SOFT | item | "Families will take some home" gives away item 2's far ring. | Drop the sentence from the case. |
| s18.md:63 | SOFT | item | Item 11 reuses Nell's own way (the taught story) in a new setting rather than a new partner's way. | Acceptable; could add a second invented partner. |
| s18.md:41 | SOFT | session pattern | Day 190's opening is used to set up teams, and the calm start is left implicit (line 31 covers it in general). The short-path Application opening is 2 minutes. | Name the calm start in the 190 opening. |
| s18.md:113 | SOFT | safety source | The frame's guide for helping tasks (the school's own grounds policy plus a state guide) is not named. The agent reads (sensitivity; safety, project work) are not listed. | Add one line. |
| s18.md:117 | SOFT | family note | The note gives only the "who does it touch?" cue, not the other card words the class uses (talk turn card, meter). | Optional. |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none
For the layers below: Section 18.3 should say whether day 190's items 1 and 2 are practice. Section plans should name the calm start on days 190 and 191.

Checked:
- Header (days, school days 135 to 160, weeks 27 to 32, kinds 3/2/4/1/1); day list (unitplan.py)
- Codes against casel-5.txt and aasl-words.txt (III.D.2)
- Retrieval days 182, 185 and 188 against retrieves and notes; unit 9 meter bridge on 182
- Skill arc: modeled 182, 185 and 188; rehearsed with partners; model withdrawn before work alone
- Items: one ask each, new invented cases, look-fors and two samples, error letters one each
- Minutes, with the arithmetic above; teacher marking time 60 minutes; respond groups capped at 4
- Safety and disclosure (school route, counselor, health's home route); role play with no pressure roles
- RS3 source verified on the web; CC BY-NC 4.0
- Short path (6 sessions) and the day 189 fold, as the scope says
- Family note in English and Spanish; costs ($10 plus $10); fidelity checklist; logic-model line
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s18.md line 121 (family note leave-out line): now names sub-skill ids, AASL.III.D.2 included.
2. s18.md line 131 (after the sources table): added the places-used list and the one-child's-way line.
3. To stay under the 1,600-word cap, cut three redundant phrases from lines 21, 23 and 125: the day 180 and 181 sentence, "No further grade 2 check follows" and the AASL description clause.
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:18": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s18.md": "259c224990e72ffe"}} -->
