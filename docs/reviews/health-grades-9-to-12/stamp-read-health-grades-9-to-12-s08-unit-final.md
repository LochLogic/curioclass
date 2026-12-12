STATUS: FAIL
Line: unit health-grades-9-to-12 8

Read docs/courses/health-grades-9-to-12/s08.md in full with its facts from data (plan_facts.py), against the frame's unit 8 row and lines naming it (the spoken record rule, getting help in a non-sensitive unit, unit 21's leave-out extension), the scope's unit 8 section, response time rule, shorter paths and course-level checks, days.csv rows 26 to 32, 35 and 79, the progression rows g9-meh-communication-channels, g9-meh-help-and-concern, g8-meh-teamwork and g8-meh-express-concern (and SEL g9-rel-ask-offer-help), the named NHES and HECAT codes, APPROACH.md, the lens, UNIT-PLAN.md and DEFAULTS.md. As found, the plan matched the layers above on days, kinds, codes, outcomes, the facts, 988 by purpose, the spoken record across days 29 and 30, the card withdrawal and the check. Two FIRMs were minute faults. Day 28 had no room for unit 7's five-minute retry, which days.csv (day 26 note) and s07 place there. In the grades 10 to 12 path, day 27 must also host the goal slot moved from day 26, and its minutes did not hold it. Verdict as found: FAIL on two FIRMs, fixed in the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:20 | FIRM | cannot run in its minutes | Day 28 is the next unit's second day, which holds unit 7's five-minute retry (days.csv day 26 note; s07 field 7). Day 28 ran 4 + 8 + 15 + 10 + 5 + 3 = 45 with no retry, so adding it made 50. | Replies 4 to 3, add "Return unit 7's marked sheets for its five-minute retry of one not-yet step (5)", model 8 to 6, compare and revise 10 to 8. Now 3 + 5 + 6 + 15 + 8 + 5 + 3 = 45, with the pair rehearsal kept at 15. |
| s08.md:42 | FIRM (same fault, short paths) | cannot run in its minutes | The 40-minute day 28 (3 + 8 + 12 + 9 + 5 + 3 = 40) had no retry. In the 70-day fold the unit's second day becomes day 29, which had no retry either. | 40 minutes: "3 to open, 5 for unit 7's retry, 5 to model, 12 of pairs and 7 of revision" (3 + 5 + 5 + 12 + 7 + 5 + 3 = 40). Fold: added "Unit 7's retry then opens day 29: open 3, retry 5, model 7, pairs 6, stations 18, exit 6" (= 45). |
| s08.md:40 | FIRM | cannot run in its minutes | In the grades 10 to 12 path, day 26 holds unit 8's readiness check, so the scope's rule moves day 26's goal slot to day 27 (s07 field 7 says so). The plan's day 27 there ran retry with map 10 + drafts 3 + model 12 + comparison 15 + exit 5 = 45, plus the slot 10 = 55. | Replaced "Fold the cast comparison into 15 minutes and use the map during the retry." with "..., using the map during the retry. Day 27 also holds the goal slot moved from day 26: slot 10, map and retry 10, Jo's drafts 2, model 9, comparison 10, exit 4. 10 + 10 + 2 + 9 + 10 + 4 = 45." |
| s08.md:3 | SOFT | wording | "weeks 6 to 6". | "week 6". |
| s08.md:1 to 135 | SOFT | form | The one-section plan has no U3 to U11 fields. Exits, supports and carried work sit in fields 2, 5 and 8, but there is no Two rooms line (a parent with one child: the pair stations and the spoken record). | Add a short U10: the adult plays the listener, and the child's turn is recorded on 29 and 30. |
| s08.md:85 | SOFT | exit | The day 28 exit "Write Ari's reply explaining why this is a request for the coordinator" reads as two asks and is awkward. | "Write Ari's reply to the coordinator." |
| s08.md:61 | SOFT | item | Item 5's stem ("cannot talk aloud", "national support service") narrows the answer toward the text route. | Keep it, or drop "national". |
| s08.md:124 | SOFT | source | F3 names "the US 988 Lifeline service listing" with no url. The FTC "Heads Up" date (August 2023) is not verified here. | Add the 988 Lifeline url, and recheck the FTC date at the expert read. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none (no section plan files exist for this course).

Checked:
- Header: days 27 to 30 and kinds. The day list matches days.csv word for word (unitplan.py).
- Codes per day: S4.12.1, S4.12.2, S4.12.3 and S4.12.10. HBO1, HBO8 and HBO4 per day. The three objectives, the standard 4 steps (I-statement, listening, help and concern), and F1 to F3 with sources.
- The card is modeled on day 27, held by pairs on day 28, and withdrawn on days 29 and 30. The spoken record runs at three stations, half on day 29 and half on day 30: 15 x 1 + 3 = 18 minutes. Any student may write or use a card.
- Retrieval on day 27: g8 teamwork and express-concern, plus the SEL support map or the one-page map, 2 + 3 = 5. Day 30 holds unit 9's grades 10 to 12 readiness (2 + 16 + 8 + 4 + 5 + 10 = 45).
- Day minutes: 27 = 45, 28 = 45 (after the fix), 29 = 45. The 40-minute days and the 70-day fold were checked. The check is 4 + 20 + 12 + 4 + 5 = 45, and 3 + 18 + 10 + 4 + 5 = 40 at 40 minutes.
- Items: every code part is asked. There is one facts-in-use item per fact and a valuing item scored on fact use. Look-fors, meet and not-yet samples and error letters are present. Marking takes 30 x 3 = 90 minutes after class. The retry is on day 32 (unit 9's second day).
- Safety: suicide and self-harm stay in unit 21, and 988 is named by purpose. The plan gives disclosure steps, another fictional case, and private nurse or counselor access. It makes no phone or parent assumption and sends no real message. The family note is in English and Spanish with the 18-or-over rule.
- Field 3 seams (unit 9 days 31 to 33, day 35 by channel choice and draft repair, day 79 none, units 19 to 21, and unit 21's leave-out extension).
- unitplan.py check.

Not checked: section plans, days, items. The FTC, 988 and HECAT MEH pages were not opened (ids MEH4.12.1, .4, .5 and MEH1.12.7 are not verified).

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s08.md line 20, day 28: added unit 7's five-minute retry and rebalanced the minutes to 45.
2. s08.md line 42: added the retry to the 40-minute day 28 (= 40) and to day 29 in the 70-day fold (= 45).
3. s08.md line 40: the grades 10 to 12 day 27 now holds the moved goal slot in 45 minutes.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:8": {"docs/courses/health-grades-9-to-12/s08.md": "0236cbc9fe452e5d"}} -->
