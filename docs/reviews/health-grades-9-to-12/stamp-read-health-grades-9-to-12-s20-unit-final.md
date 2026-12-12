STATUS: FAIL
Line: unit health-grades-9-to-12 20

Read docs/courses/health-grades-9-to-12/s20.md in full with its plan_facts output, against the frame's unit 20 row and its sensitive-unit, card (conflict steps limited to calming and help-seeking), safety and expert-read lines, the scope's unit 20 section, response-time, sensitive-units and shorter-path text, days.csv days 72 to 77, progression rows g9-v-abuse-and-dating-violence and g8-v-dating-and-assault (one hop), NHES S4.12.4 and S4.12.6, HECAT V.HBO4, 8 and 9, APPROACH.md, UNIT-PLAN.md, the health lens and DEFAULTS.md. Verdict as found: one FIRM. The help card gives the national dating abuse help line number (and the teacher note names 988), but field 10 sources the help card only for its child abuse and sexual assault entries. The number itself is right, yet no named source or "source to check" covers it. Fixed in field 10. Everything else agrees with the layers above: the day list word for word; the leave-out and leave-in notes; the day 59 note and the 18-or-over rule; consent supplied whether or not unit 19 was taught; no confronting, mediating or negotiating in abuse; the card plays the pressure; the counselor knows the dates; the disclosure steps; the help lines named by purpose; the state sexting rule on day 74; retrievals on days 73 and 74; grades 10 to 12 readiness on day 72; the card withdrawn for day 74's last task; both self-checks; the unit 19 retry on day 74 and the unit 20 retry on day 77. All days sum to 45 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:106 (help card at :92, 988 at :23) | FIRM | source | The help card names the dating abuse help line number, and the teacher note names the 988 line, but the cited source covers only the child abuse and sexual assault entries. The claim has no named source or "source to check". | Field 10: add "the dating abuse help line number and the 988 line, source to check at the expert read". |
| s20.md:49 | SOFT | exit | Item 2: the case says Ari wants the portrait "in the print edition only", which gives the limited permission away. | Leave the limit out of the case ("Ari is fine with some uses, not others") and let the student state one. |
| s20.md:48 | SOFT | exit | Item 1: the cover debate is already settled (both colors go on the ballot), so asking for a calming step is thin. The "settle" part of S4.12.6 is only implied. | Leave the case unsettled ("both get louder at the table") and ask for the response. |
| s20.md:17 | SOFT | card | The card is held on day 73 and on day 74 until the last task; APPROACH says a returning skill gets the card for one day. days.csv sets this, so it is not a fault. | none needed in the plan; note for the approach page owner |
| s20.md:5 | SOFT | wording | "weeks 15 to 15". | "week 15". |
| s20.md:88 | SOFT | supplies | Field 8 gives no cost; the frame names $2 for this unit. | Add "Cost about $2 in printing." |
| s20.md:131 | SOFT | wording | "Review 10" on the check day does not say what students do in those minutes. | "Students reread and finish their own answers 10." |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (section plans not opened)

Checked:
- Header, day span, week 15, kinds 1/1/1, the single section 20.1
- Day list against days.csv, word for word (script)
- Leave-out and leave-in notes, the unit 10 extension, the day 59 family note, the 18-or-over rule, both language versions
- Retrieval rows on days 73 and 74 against `retrieves`; calming only from the conflict steps; the grades 10 to 12 readiness on day 72
- Three objectives, HBO mapping by day, the step card and its withdrawal
- Check items 1 to 8: codes, parts, F1 and F2 in use, valuing scored on the reason, taught-before-assessed, look-fors and samples; exits 73 and 74
- Facts F1 and F2 and their dated sources; help line numbers (dating abuse, sexual assault and child abuse lines all correct)
- Minutes on days 73 to 75 and the grades 10 to 12 day 75 variant; marking time 30 x 3
- Sensitivity: no role play of a person who harms, no confronting or negotiating in abuse, no blame, no personal questions, disclosure steps
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s20.md:106 (field 10): added "the dating abuse help line number and the 988 line, source to check at the expert read" after the help card source.
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:20": {"docs/courses/health-grades-9-to-12/s20.md": "4a88faf485ab61e5"}} -->
