STATUS: FAIL
Line: unit health-grades-3-to-5 4

I read docs/courses/health-grades-3-to-5/s04.md in full with its plan_facts view, along with the frame row and the spoken-step rule, the scope section, days.csv days 17 to 22, the four owned progression rows and their one-hop rows, the ids named, APPROACH.md and UNIT-PLAN.md. The unit matches the layers above. Its day span, kinds, codes and HBOs, retrieval days, card withdrawal on day 20, self-checks on days 18 and 20, and the spoken I-statement record all agree: 10 students on day 20 (5 pairs x 2 minutes = 10 minutes) and 20 on day 21 (10 pairs x 2 minutes = 20 of 22 minutes). The two-setting listening record agrees, and so do the bullying controls (a card plays the line, no joint talk, the CDC 2024 three-part definition). I found one FIRM. The day 19 listening record gave all 30 students the same two messages at three stations in the same room, so later listeners would not hear an unfamiliar message, which the frame requires for NHES.S4.5.2. It is fixed. Verdict as found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-3-to-5/s04.md:43 | FIRM | contradicts frame | Item 2's first setting uses only two messages for 15 pairs over five rounds in one room, so the message is not unfamiliar (frame End-of-unit evidence; days.csv day 19). | Fixed: messages are now drawn from a stack of 30 different written messages so no listener has heard theirs, and the two old messages stay as examples. |
| s04.md:51 | SOFT | time | Day 19 gives 7 minutes to first teaching of bullying: definition, two cases, roles, a modeled witness line and pair rehearsal (5+7+15+3 = 30). The plan does not say what the 12 pairs away from the stations do in each round. | Say that pairs not at a station keep rehearsing support-and-report lines on new card scenes. |
| s04.md:51 | SOFT | card | "pairs may use the listening card for a rehearsal before their turn" is unclear on whether the card is away during the recorded turn. | Add "card away during the recorded turn". |
| s04.md:72 | SOFT | register source | The Source column says "Item N, anticipated", not "from memory" (UNIT-PLAN field 6, rule 16). | Write "From memory (item N)". |
| s04.md:62 | SOFT | exit near practice | The day 18 exit (Ivo, the quiet game, a lost mat) is close to the day 18 practice "a player looking for a quieter game". | Change the exit to a different need. |
| s04.md:84 | SOFT | repair case | The day 22 repair case (a group hides a child's coat all week) repeats the day 19 teaching case (a group hides a child's brushes). | Use another pattern, such as a group taking a child's ball every recess. |
| s04.md:44 to 47 | SOFT | items close | Items 4 and 6 are both witness choices on a group that repeatedly shuts a child out. | Make item 6 a different kind of harm. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: the day 22 plan (unit 5) must hold its own exit while its five exit minutes go to the unit 4 repair, as days.csv says.

Checked:
- Day list against days.csv (unitplan.py), kinds, codes, retrieval rows and days
- Card withdrawal on day 20, self-checks on days 18 and 20
- Spoken-step and listening record timing on days 19 to 21 (arithmetic above)
- All six items with look-fors and two samples, valuing scored on the reason, one facts-in-use item for the one listed fact
- CDC bullying definition, HECAT and NHES ids, the seams in field 3 against days 25 to 29, 40, 50, 52, 77 and 78
- APPROACH fields (objectives, skill steps, words, frames, family note EN and ES) and the sensitivity lines

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:43, item 2: the day 19 messages now come from a stack of 30 different written messages so each listener's message is unfamiliar.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-3-to-5:4": {"docs/courses/health-grades-3-to-5/s04.md": "48074ff1cff4340d"}} -->
