STATUS: FAIL
Line: unit physical-education-grades-6-to-8 17

I read docs/courses/physical-education-grades-6-to-8/s17.md in full, along with its plan_facts output. I judged it against the frame's unit 17 row and every frame line that names the unit (the seams, the mid-year check, the cross-subject leans and the model carries). I also checked it against the scope's unit 17 section, the mid-year check, the 64-session and ten-day paths and the candidate table, against days.csv days 216 to 243, and against the progression rows g8-volley, g8-net-wall-play, g8-net-wall-tactics and g8-problem-methods, one hop along assumes and hands_on. The plan agrees with the layers above on the day span, the one section, the kinds, the codes, the retrieval days 219 and 226, the baseline on 219, the two check days, the respond day 230, the carried closure watch (225) and the carried placed-shot watch (227), the method records (224 net game, 226 invasion game), the short paths and the mid-year handoff. The day list matches days.csv. One FIRM was found: a key sample answer chose a tactically wrong shot. It is fixed. Every timed block adds up for 30 students.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:50 | FIRM | wrong content (key sample) | Item 5's "meets" sample sent the lift deep right, the way the receiver is already moving ("moving across"). Its stated reason argues for the opposite side, and it half-commits error E (ignoring the receiver's movement). | Done: Meets with "Lift it deep left, behind the receiver, because they are up front and moving the other way." |
| s17.md:11 | SOFT | cue wording | Day 219 never says the second cue in the days.csv words "away from them, short or deep"; it paraphrases ("Aim away from the opponent", short drop or deep clear). | Quote the cue as the card's words on 219. |
| s17.md:68 | SOFT | check minutes | On 229, items 5, 6a and 6b (a drawing plus two four-question record reads) fit the 5-minute closure only because students point to entries. It is also unclear whether the 40-second oral replies are an alternative or for everyone. | Say the oral reply is the alternative for students who need it, and that written answers point to entries. |
| s17.md:72 | SOFT | short path | On the 64-session path, day 227's invasion block is 16 minutes. days.csv and the scope say "about 20 minutes". | Accept as "about 20", or take 2 minutes from the doubles block. |
| s17.md:121 | SOFT | supplies | Field 8 does not list the cone goals and pinnies that day 226's reprise of unit 16 needs. | Add "cone goals and pinnies from unit 16 (226)". |
| s17.md:63 | SOFT | space | Day 220 runs about 8 low-net courts and 10 wall lanes at once. The only space fallback is "move to a gym". | Name a two-station version for a small space. |
| s17.md:57 | SOFT | scored earlier work | The 224 and 226 records get a partner check and a one-minute revise, but no written teacher feedback before 229 judges them (UNIT-PLAN field 5). The 229 explanation is new work, so this is not a fault. | Have partners write one note on the record. |
| s17.md:64 | SOFT | wording | days.csv calls 225's watch a "closure watch", but it runs in focus minutes (15 pairs x 80 s). | Call it "the last-Fluency-day watch, confirmed in closure". |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Header days, school days (359 to 377, which is 39 to 57 in grade 8), weeks and kind counts against days.csv.
- The day list matches days.csv word for word (unitplan.py PASS, and read by eye).
- Codes per day against the frame and scope; the carried ~S1.8.10, S1.8.11, S1.8.12 and ~S3.8.9 claims; standard lines grepped in shape-pe-2024.txt.
- Retrieval rows (219, 226) against days.csv `retrieves`. No readiness check is placed, which is right.
- The skill arc goes wall, then net, then singles and doubles, then game. First tries are watched in waves of five. Cards are withdrawn before 225.
- Items 1 to 7: one ask each, new cases, look-fors with meets and misses samples, owner 17.1, each assessed after it is taught.
- Minutes, with the arithmetic: the daily 45, 219, 220, 224, 225, 226, 227, 228 (6 x 4 min; 80 s = 2 x (16 + 15 + 9)), 229, and the short-path days 225 and 227.
- APPROACH unit fields 2, 5, 7, 8, 9 and 10, plus EL words and sentence frame, supports, and sensitive ground.
- Safety: lanes, swing space, one pair per court, stray-ball freeze, eye protection, weather. I confirmed by web check that the Alberta source (SPHEReS, Injury Prevention Centre, University of Alberta) covers swing clearance and eye protection.
- unitplan.py check before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s17.md:50, item 5: the meets sample now reads "Lift it deep left, behind the receiver, because they are up front and moving the other way."
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:17": {"docs/courses/physical-education-grades-6-to-8/s17.md": "01688f71e7795650"}} -->
