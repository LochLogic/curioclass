STATUS: FAIL
Line: unit health-grades-3-to-5 21

I read docs/courses/health-grades-3-to-5/s21.md in full with its plan_facts view. I judged it against the frame (the unit 21 row, the sensitive-unit and sensitivity-read lines, the seams), the scope and sequence (the unit 21 section, the retrieval table, the left-out sensitive unit rule and its family-note days, the end-of-unit check rule), the days.csv rows for days 82 and 84 to 89, and the health.csv rows g5-sh-consent-and-health, g4-sh-body-changes and g4-v-limits-and-respect. I also read the health APPROACH page, the lens, STANDARD.md section 5, the AGENTS.md read rules, and the codes named. The leave-out note, the practiced-not-scored codes, the bridge-form retrieval on day 86, the question box (collected day 86, answered day 87), the scripted rehearsal with the card playing the pressure, the HIV and disclosure controls, the self-checks and the day 89 private return all agree with the layers above. One FIRM was found: the family note was scheduled for day 84 (unit 20's removable day), but days.csv day 82 and the scope send it on day 82, four weeks before, so that it never rides on a removable unit's day. I fixed it. Verdict as found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s21.md:97 | FIRM | contradicts layer above (days.csv day 82, scope "Shorter path") | "Send on the scheduled day 84, two weeks before the unit, even if unit 20 is left out." Day 84 is removable unit 20's day. The layers above send unit 21's note on day 82, four weeks before. | "Send on day 82 (unit 19), four weeks before the unit, with unit 20's note, so it never rides on a removable unit's day." (done) |
| s21.md:109 | FIRM (same fault) | contradicts layer above | "Check the day 84 note in both languages" | "Check the day 82 note in both languages" (done) |
| s21.md:60 | SOFT | time | Day 86 gives 6 minutes to teach four facts (puberty timing and sweat, consent, HIV treatment and prevention, everyday contact) and to model the nurse ask. The slips get only part of the final 2 minutes. | Read the four facts from one printed card (about 3 minutes), or move the nurse model into day 87's question-box answers. |
| s21.md:22 | SOFT | approach field | The teacher's own views note says only "Check assumptions about families, gender, supplies and development". APPROACH asks for one way to keep those assumptions out of the room. | Add one way, for example "use the cases' names and families as written and answer questions in general terms". |
| s21.md:54 | SOFT | age fit | Item 5 and fact 3 say "sexually transmitted infections". The frame and the progression row say "HIV and other infections". HECAT SH.HBO6 does name STIs. | The sensitivity read confirms the term against the HECAT SH 3-5 expectations, or the plan uses "HIV and other infections". |
| s21.md:85 | SOFT | error register | Error G ("met on day 87") is the does-not-yet answer for no item. | Make it item 2b's miss, or mark it "watch for". |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none found. Section plans were not opened.
Generator note (scripts/unit_skeleton.py, not a FIRM against the unit): the section 2 skel lines say "(practiced on these days; owned and assessed in this unit on its unmarked days)". For a sensitive unit that owns no indicator this contradicts days.csv's "practiced, not scored: this sensitive unit owns none".

Checked:
- Day list against days.csv, word for word (script): both rows match.
- Days 86 and 87, school days 428 and 433, the kinds, the codes and the retrievals against days.csv, the frame and the scope.
- Sensitive controls: the leave-out note on the first page (what it covers, outcomes and indicators, what the course still meets, who is affected, who decides, 18 and over), the family note in English and Spanish with dates and opt-out, no role play of pressure, no body images, the HIV no-blame rule, an anonymous question box with private routing, disclosure steps naming the hotline and 988 by purpose.
- Items 1a to 7: new cases, one ask each, look-fors and two sample answers. Valuing is scored on the fact-based reason. The check is taken without the card, and the card is withdrawn on day 86 before the individual retry.
- Minutes: day 86 2 + 5 + 6 + 5 + 3 + 3 + 4 + 2 = 30, day 87 2 + 5 + 8 + 10 + 3 + 2 = 30, day 89 2 + 22 + 4 + 2 = 30. Marking is 30 x 2 = 60 minutes.
- Facts against general knowledge: HIV is not spread by everyday contact, treatment lets people live well, puberty timing varies. No medical advice beyond washing with soap and water.
- Codes NHES.S4.5.4 and S1.5.7, and HECAT SH.HBO1, HBO4 and HBO6.
- unitplan.py check: PASS on s21.md before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s21.md line 97: the family note is sent on day 82 (unit 19), four weeks before the unit, not on day 84. Line 109's sensitivity-read pointer was changed to day 82 to match.
unitplan.py check: 0 failures on s21.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-3-to-5:21": {"docs/courses/health-grades-3-to-5/s21.md": "660c4474987621d2"}} -->
