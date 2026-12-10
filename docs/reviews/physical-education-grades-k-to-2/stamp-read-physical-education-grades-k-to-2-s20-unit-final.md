STATUS: FAIL
Line: unit physical-education-grades-k-to-2 20

Read cold: docs/courses/physical-education-grades-k-to-2/s20.md in full with plan_facts.py; the frame's unit 20 row, its seams (g1-move-words to g2-chase-flee, g2-chase-flee to g3-safe-movement), the tactics-question model and the grade 2 year-end check row; the scope's unit 20 section, assessment pattern, readiness rule, course-level checks and shorter path; days.csv rows 213 to 218 (plus 212, 219, 226, 227 for the seams); progression rows g2-chase-flee, g1-move-words, g1-travel-ways and g3-safe-movement; SHAPE.S2.2.2 and S3.2.5; the PE APPROACH, lens and AGENTS.md read rules. As found, the unit was sound in its day span, kinds, codes, check, timing arithmetic and skill arc, but it failed on three FIRMs: it taught a coined cue ("look, slow, turn") in place of the frame's cues, its shorter-path line contradicted the scope's placement of the dropped freeze-tag day, and field 8 left out the frame's "no one is a target" safety control. All three are fixed in the unit plan, and the read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:10, 14 | FIRM | contradicts frame (cues) | The frame's cues are "dodge, change direction, find open space, fake" and "change on the signal" (unit 8, review). The plan taught and recalled "look, slow, turn", which the frame never names. | Day 213: "Give the cues “dodge, change direction, find open space, fake” and review unit 8's “change on the signal.”" Day 217 closure: "recall the cues at closure". |
| s20.md:16 | FIRM | contradicts scope (shorter path) | The scope's shorter-path table says "unit 20: 215 (freeze tag moves into day 216's game)". The plan put all of day 215's practice into day 217. | "On the 64-session path, the freeze-tag jump-and-rejoin moves into day 216's game (scope), and the naming practice folds into an early round on day 217 (days.csv)." |
| s20.md:78 | FIRM | safety control missing | The frame's safety line is "Tag with no elimination ... no one is a target". Field 8 did not carry "no one is a target" or say "no one out". | Added "Play with no one out, and no one is a target." after the light-touch rule. |
| s20.md:39, 40 | SOFT | item | The 2a stem ("The straight path is crowded") and the 2b stem ("Two players are ahead") half-suggest "go around". | Optional: use a stem that names the space without naming the obstacle. |
| s20.md:38 | SOFT | code column | "Unit 8 travel review" stands where a code goes. | Optional: "~SHAPE.S1.2.1 (unit 8, review)". |
| s20.md:12 | SOFT | time | Days 214 to 216 give no minute sum. Day 214's 12 minutes of group watches fit, but this is not shown. | Optional: add a one-line sum for day 214. |
| s20.md:78 | SOFT | space | Play groups of three or four (eight to ten tag areas) sit beside watch groups of five. The plan does not say how the areas are laid out in a gym. | Optional: name the number of areas and their size in the room sketch. |
| s20.md:72 | SOFT | time | Two minutes of day 219's instant activity for the response leave about one minute for the dance retrieval. | Section plan to confirm. |
| s20.md:92 | SOFT | source | The page anchor #page=78 and the printed pages 71 to 72 differ by the same 7-page offset that s02, s03 and s08 use, so they are consistent. The tag content of those pages was not reopened. | none needed |

Counts: 3 FIRM, 6 SOFT.

For the layer above: The scope's "Shorter path" table (docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md, Grade 2 row) says "unit 20: 215 (freeze tag moves into day 216's game)". Its own rule and days.csv day 215 say that the practice "folds into the next Fluency day of the unit" (day 217). Suggested change: make them agree. Either the scope reads "unit 20: 215 (freeze tag's jump-and-rejoin moves into day 216's game; its practice into day 217)", or days.csv day 215 gets the same wording. The unit plan now names both.
For the layers below: the section plan (u20-*.md) should use the frame's cues, not "look, slow, turn", if it copied them (not opened).

Checked:
- The day span 213 to 218, weeks 22 to 24, kinds 2/2/1/1, one section, and the S2.2.2 code on every day all match the frame, scope and days.csv. The day list matches word for word (unitplan.py).
- The check: skill task, knowledge (one chase move and one flee move) and conduct (S3.2.5 review, from practice) match the frame. There is no respond day, and the response goes to day 219's instant activity. The course-level check on days 226 and 227 matches.
- Retrieval only on day 213 (g1-move-words, g1-travel-ways), with no readiness check, as the scope says. The progression handoffs (assumes, hands_on) are correct.
- Skill arc: teacher-watched first tries (days 213 and 214) lead to freeze tag (215), a new area with changing chasers (216) and the check. The card is withdrawn on day 216, before the check. The baseline cue equals the skill-task cue.
- Items: one ask each, look-fors and two sample answers each, and each assessed after it is taught.
- Time: day 213 (2+3+4+18+1+1+1=30; six 60-second watches), day 217 (30; 6 x 2-minute visits within 13 minutes), day 218 (30; 6 x (5 x 30 s + 30 s) = 18 minutes) and the response (20 + 2 x 50 s = 2 minutes).
- Safety: light touch on the shoulder or back, no elimination, boundaries away from walls, water and shade, wet-weather room, small-room path, injury and nurse guidance, adaptations and private marks. Every APPROACH field is present. The PEI safety source and its page offset are consistent with the other units that cite it.
- unitplan.py check: PASS on s20.md before and after the fixes.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s20.md:10 and :14: the frame's cues replace "look, slow, turn" (day 213 teaching, day 217 closure recall).
2. s20.md:16: the shorter-path line now places the jump-and-rejoin in day 216's game (scope) and the naming practice in day 217 (days.csv).
3. s20.md:78: added "Play with no one out, and no one is a target."
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:20": {"docs/courses/physical-education-grades-k-to-2/s20.md": "20ffeaf1f6bbfb05"}} -->
